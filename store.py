filename = "store.csv"

def register_item(item):
    try:
        with open(filename, 'a') as file:
            file.write(f"{item}\n")
        return True
    except Exception:
        return False
    
def get_all_items():
    items = []
    try:
        with open(filename, 'r') as file:
            for line in file:
                code, name, price = line.strip().split(',')
                items.append({'code': code, 'name': name, 'price': float(price)})
    except FileNotFoundError:
        pass
    return items

def get_item_by_code(code):
    try:
        with open(filename, 'r') as file:
            for line in file:
                item_code, name, price = line.strip().split(',')
                if item_code == code:
                    item = {'code': item_code, 'name': name, 'price': float(price)}
                    return item
    except FileNotFoundError:
        pass
    return None