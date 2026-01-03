import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import api from '../services/api'
import { useAuth } from '../contexts/AuthContext'
import { toast } from 'react-toastify'

const Checkout = () => {
  const { cart, user, clearCart } = useAuth()
  const navigate = useNavigate()
  const [loading, setLoading] = useState(false)
  const [region, setRegion] = useState(user?.region || '')

  const total = cart.reduce((sum, item) => sum + parseFloat(item.price) * item.quantity, 0)

  const handlePlaceOrder = async () => {
    if (cart.length === 0) {
      toast.error('Your cart is empty')
      return
    }

    if (!region) {
      toast.error('Please select a region')
      return
    }

    setLoading(true)

    try {
      // Create orders for each item in cart
      const orderPromises = cart.map(item =>
        api.post('/api/orders/create/', {
          product_id: item.product_id,
          region: region,
          order_value: (parseFloat(item.price) * item.quantity).toFixed(2),
          order_status: 'success'
        })
      )

      const orders = await Promise.all(orderPromises)
      
      // Process payments for each order
      const paymentPromises = orders.map(orderResponse =>
        api.post('/api/payments/simulate/', {
          order_id: orderResponse.data.order_id,
          payment_method: 'credit_card'
        })
      )

      await Promise.all(paymentPromises)

      clearCart()
      toast.success('Order placed successfully!')
      navigate('/orders')
    } catch (error) {
      console.error('Failed to place order:', error)
      toast.error(error.response?.data?.error || 'Failed to place order')
    } finally {
      setLoading(false)
    }
  }

  if (cart.length === 0) {
    return (
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="text-center py-12">
          <h2 className="text-2xl font-bold text-gray-900 mb-4">Your cart is empty</h2>
          <button
            onClick={() => navigate('/products')}
            className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-md text-lg font-medium"
          >
            Continue Shopping
          </button>
        </div>
      </div>
    )
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <h1 className="text-3xl font-bold text-gray-900 mb-8">Checkout</h1>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        <div className="bg-white shadow rounded-lg p-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Order Summary</h2>
          <div className="space-y-4">
            {cart.map((item) => (
              <div key={item.product_id} className="flex justify-between border-b pb-4">
                <div>
                  <p className="font-medium">{item.name}</p>
                  <p className="text-sm text-gray-600">Qty: {item.quantity}</p>
                </div>
                <p className="font-semibold">
                  ${(parseFloat(item.price) * item.quantity).toFixed(2)}
                </p>
              </div>
            ))}
            <div className="pt-4 border-t">
              <div className="flex justify-between text-xl font-bold">
                <span>Total:</span>
                <span className="text-blue-600">${total.toFixed(2)}</span>
              </div>
            </div>
          </div>
        </div>

        <div className="bg-white shadow rounded-lg p-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Shipping Information</h2>
          <div className="space-y-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Region
              </label>
              <select
                value={region}
                onChange={(e) => setRegion(e.target.value)}
                className="w-full border border-gray-300 rounded-md px-3 py-2"
                required
              >
                <option value="">Select Region</option>
                <option value="US">US</option>
                <option value="EU">EU</option>
                <option value="ASIA">ASIA</option>
              </select>
            </div>
            <div className="pt-4">
              <button
                onClick={handlePlaceOrder}
                disabled={loading || !region}
                className="w-full bg-blue-600 hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed text-white px-6 py-3 rounded-md text-lg font-medium"
              >
                {loading ? 'Processing...' : 'Place Order'}
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Checkout

