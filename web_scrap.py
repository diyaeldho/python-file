# import requests

# url='https://www.siteinspire.com/websites/category/corporate'

# response=requests.get(url)

# print(response.status_code)
# print(response.text[:500])

# url='https://www.siteinspire.com/websites/category/corporate'

# response=requests.get(url)

# if response.status_code==200:
#     print("Page fetched successfully")
# else:
#     print("Failed to fetch page:")

# print("URL:",response.url)
# print("Enciding:",response.encoding)
# print("headers:",response.headers)
# print("Content:",response.text[:200])

# try:
#     response=requests.get(url,timeout=10)
#     response.raise_for_status()

#     print("Wesite fetched successfullly")

# except requests.exceptions.RequestException as e:
#     print("Error:",e)


# import requests
# from bs4 import BeautifulSoup

# url='https://www.siteinspire.com/websites/category/corporate'

# response=requests.get(url)
# soup=BeautifulSoup(response.text,'html.parser')
# print(soup)


# from bs4 import BeautifulSoup

# html="""
# <html>
# <body>
#   <h1 id="product">Laptop</h1>
#   <p>Learning Web Scraping</p>
#   <p class="price">500</p>
#   <p class="price">800</p>
# </body>
# </html>
# # """
# soup=BeautifulSoup(html,'html.parser')
# heading=soup.find('h1')
# print(heading)

# price=soup.find('p',class_='price')
# print(price.text)

# product=soup.find(id='product')
# print(product.text)

# prices=soup.find_all('p',class_='price')
# for price in prices:
#     print(price.text)

# print(product.get_text())

# print(product.get_text(strip=True))

# first_price=soup.select_one('.price')
# all_price=soup.select('.price')
# print(first_price.text)

# for price in all_price:
#     print(price.text)


# html="""
# # <img src="diwali.jpeg" alt="Diwali Gifts">
# <a href="https://google.com">Visit Website</a>
# """
# soup=BeautifulSoup(html,'html.parser')

# # image=soup.find('img')
# link=soup.find('a')

# print(image.get('src'))
# print(image.get('alt'))
# print(link.get('href'))



