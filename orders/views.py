def remove_from_cart(request, product_id):
    """Удаление товара из корзины"""
    cart = request.session.get('cart', {})
    product_id_str = str(product_id)
    
    if product_id_str in cart:
        del cart[product_id_str]
        request.session['cart'] = cart
        messages.success(request, 'Товар удален из корзины')
    
    return redirect('orders:cart')

def update_cart_quantity(request, product_id):
    """Обновление количества товара в корзине"""
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 0))
        cart = request.session.get('cart', {})
        product_id_str = str(product_id)
        
        if quantity > 0:
            cart[product_id_str] = quantity
        elif product_id_str in cart:
            del cart[product_id_str]
        
        request.session['cart'] = cart
        messages.success(request, 'Корзина обновлена')
    
    return redirect('orders:cart')