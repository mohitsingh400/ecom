import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import api from '../services/api'
import { useAuth } from '../contexts/AuthContext'
import { toast } from 'react-toastify'

const ProductDetail = () => {
  const { id } = useParams()
  const navigate = useNavigate()
  const [product, setProduct] = useState(null)
  const [inventory, setInventory] = useState(null)
  const [loading, setLoading] = useState(true)
  const { addToCart, isAuthenticated, user } = useAuth()

  useEffect(() => {
    fetchProduct()
    if (user?.region) {
      checkInventory()
    }
  }, [id, user])

  const fetchProduct = async () => {
    try {
      const response = await api.get(`/api/products/${id}/`)
      setProduct(response.data)
    } catch (error) {
      console.error('Failed to fetch product:', error)
      toast.error('Failed to load product')
      navigate('/products')
    } finally {
      setLoading(false)
    }
  }

  const checkInventory = async () => {
    try {
      const region = user?.region || 'US'
      const response = await api.get(`/api/inventory/check/${id}/${region}/`)
      setInventory(response.data)
    } catch (error) {
      console.error('Failed to check inventory:', error)
    }
  }

  const handleAddToCart = () => {
    if (!isAuthenticated) {
      toast.error('Please login to add items to cart')
      navigate('/login')
      return
    }
    addToCart(product)
    toast.success('Product added to cart!')
  }

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
      </div>
    )
  }

  if (!product) {
    return null
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="bg-white rounded-lg shadow-lg overflow-hidden">
        <div className="md:flex">
          <div className="md:flex-shrink-0 p-8">
            <div className="h-64 w-full bg-gray-200 rounded-lg flex items-center justify-center">
              <span className="text-gray-400 text-4xl">📦</span>
            </div>
          </div>
          <div className="p-8 flex-1">
            <h1 className="text-3xl font-bold text-gray-900 mb-4">{product.name}</h1>
            <div className="mb-4">
              <span className="text-4xl font-bold text-blue-600">
                ${parseFloat(product.price).toFixed(2)}
              </span>
            </div>
            <div className="mb-4">
              <span className="inline-block bg-gray-100 text-gray-800 px-3 py-1 rounded-full text-sm font-medium">
                Region: {product.region}
              </span>
            </div>
            {inventory && (
              <div className="mb-4">
                <p className="text-sm text-gray-600">
                  Stock Level: <span className="font-semibold">{inventory.stock_level}</span>
                </p>
                <p className={`text-sm ${inventory.available ? 'text-green-600' : 'text-red-600'}`}>
                  {inventory.available ? '✓ In Stock' : '✗ Out of Stock'}
                </p>
              </div>
            )}
            <div className="mt-6">
              <button
                onClick={handleAddToCart}
                disabled={inventory && !inventory.available}
                className="w-full bg-blue-600 hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed text-white px-6 py-3 rounded-md text-lg font-medium"
              >
                {inventory && !inventory.available ? 'Out of Stock' : 'Add to Cart'}
              </button>
            </div>
            <div className="mt-4">
              <button
                onClick={() => navigate('/products')}
                className="w-full bg-gray-200 hover:bg-gray-300 text-gray-800 px-6 py-3 rounded-md text-lg font-medium"
              >
                Back to Products
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default ProductDetail

