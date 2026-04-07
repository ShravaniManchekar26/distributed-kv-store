import requests

def replicate(nodes, key, value):
    results = []
    for node in nodes:
        try:
            res = requests.post(
                f"{node}/put",
                json={"key": key, "value": value}
            )
            results.append(res.json())
        except:
            results.append({"error": f"{node} failed"})
    return results