import requests
from bs4 import BeautifulSoup
import csv

def scrape_product_data(url):
    """
    سكربت لاستخراج أسماء وأسعار المنتجات من صفحة ويب معينة وحفظها في ملف CSV.
    يوضح مهارات التعامل مع HTML و HTTP Requests.
    """
    try:
        response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
        response.raise_for_status() # التأكد من نجاح الاتصال
        
        soup = BeautifulSoup(response.text, 'html.parser')
        products = []
        
        # افتراض أن المنتجات داخل عناصر تحمل كلاس 'product-item'
        for item in soup.find_all('div', class_='product-item'):
            name = item.find('h2', class_='title').text.strip()
            price = item.find('span', class_='price').text.strip()
            products.append({'name': name, 'price': price})
            
        # حفظ البيانات في ملف CSV
        with open('products.csv', 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=['name', 'price'])
            writer.writeheader()
            writer.writerows(products)
            
        return products
    
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return None

# مثال للاستخدام
# data = scrape_product_data('https://example.com/products')
