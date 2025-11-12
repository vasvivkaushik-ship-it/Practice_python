def https_status(status):
    match status:
        case 200:
            return "OK"
        case 404:
            return "Not found"
        case 500:
            return "error found"
        case "apple":
            return "It's a fruit"
print(https_status("apple"))
