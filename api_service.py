import requests

def fetch_from_openfoodfacts(barcode):
    """
    Fetches product details from OpenFoodFacts API using a barcode.
    Returns a simplified product dict or None if not found.
    """
    url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"

    try:
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            data = response.json()

            # status 1 means product was found
            if data.get("status") == 1:
                product = data["product"]
                return {
                    "product_name": product.get("product_name", "Unknown"),
                    "brands": product.get("brands", "Unknown"),
                    "barcode": barcode,
                    "ingredients": product.get("ingredients_text", ""),
                    "category": product.get("categories", "General"),
                    "image": product.get("image_url", ""),
                }
        return None

    except requests.exceptions.RequestException as e:
        print(f"API Error: {e}")
        return None