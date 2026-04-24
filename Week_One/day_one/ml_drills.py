import copy

def fraudOnlyList(trans):
    fraudOnly = []
    for t in trans:
        if t['is_fraud']:
            fraudOnly.append(t['amount'])
    return fraudOnly

def averageAmount(trans):
    total = 0
    for t in trans:
        total += t['amount']
    return round((total / len(trans)), 3)

def listOfDicts(oldDicts):
    newDicts = copy.deepcopy(oldDicts)
    for transaction in newDicts:
        if transaction['amount'] > 1000:
            transaction['risk'] = 'high'
        else:
            transaction['risk'] = 'low'
    return newDicts

transactions = [
    {"id": 1, "amount": 250.0, "is_fraud": False},
    {"id": 2, "amount": 9999.99, "is_fraud": True},
    {"id": 3, "amount": 45.0, "is_fraud": False},
    {"id": 4, "amount": 8750.0, "is_fraud": True},
    {"id": 5, "amount": 12.50, "is_fraud": False},
]