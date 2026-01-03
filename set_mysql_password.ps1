# PowerShell script to set MySQL password in .env file
# Usage: .\set_mysql_password.ps1

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "MySQL Password Configuration" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if .env exists
if (-not (Test-Path .env)) {
    Write-Host "ERROR: .env file not found!" -ForegroundColor Red
    Write-Host "Please create .env file first using env_template.txt" -ForegroundColor Yellow
    exit 1
}

Write-Host "Current .env DB_PASSWORD setting:" -ForegroundColor Yellow
$currentPassword = (Get-Content .env | Select-String "DB_PASSWORD=").ToString()
Write-Host $currentPassword -ForegroundColor Gray
Write-Host ""

# Prompt for password
Write-Host "Enter your MySQL root password:" -ForegroundColor Green
Write-Host "(Press Enter if MySQL root has no password)" -ForegroundColor Gray
$password = Read-Host -AsSecureString
$passwordPlain = [Runtime.InteropServices.Marshal]::PtrToStringAuto(
    [Runtime.InteropServices.Marshal]::SecureStringToBSTR($password)
)

# Update .env file
$envContent = Get-Content .env
$newContent = $envContent | ForEach-Object {
    if ($_ -match "^DB_PASSWORD=") {
        "DB_PASSWORD=$passwordPlain"
    } else {
        $_
    }
}
$newContent | Set-Content .env

Write-Host ""
Write-Host "✅ .env file updated!" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "1. Verify MySQL is running" -ForegroundColor White
Write-Host "2. Run: python manage.py check --database default" -ForegroundColor White
Write-Host "3. If successful, run: python manage.py migrate" -ForegroundColor White

