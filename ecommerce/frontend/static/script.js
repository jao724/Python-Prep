document.addEventListener('DOMContentLoaded', () => {
    const productGrid = document.getElementById('product-grid');

    fetch('/api/products')
        .then(response => response.json())
        .then(products => {
            products.forEach(product => {
                const card = document.createElement('div');
                card.className = 'product-card';

                card.innerHTML = `
                    <img src="${product.image}" alt="${product.name}">
                    <h2>${product.name}</h2>
                    <p>\$${product.price.toFixed(2)}</p>
                `;

                productGrid.appendChild(card);
            });
        })
        .catch(error => console.error('Error al cargar los productos:', error));
});
