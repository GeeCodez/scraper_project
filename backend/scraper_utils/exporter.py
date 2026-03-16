import csv 

def export_products_to_csv(products,filename="products.csv"):
    """
    save parsed products to a CSV file.
    'products' should be an iterable (generator or a list)
    """

    with open(filename,"w",newline="",encoding="utf-8") as file:
        fieldnames=["name","url","price_range","type"]
        writer=csv.DictWriter(file,fieldnames=fieldnames)
        writer.writeheader()
        
        count=0
        for product in products:
            writer.writerow(product)
            count+=1

        return f"{count} products saved to {filename}"