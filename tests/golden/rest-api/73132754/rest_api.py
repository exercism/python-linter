import json

class RestAPI:
    def __init__(self, database=None):
        if database is None:
            database = {"users": []}
        self.database = database

    def get(self, url, payload=None):
        if payload != None:
            payload = json.loads(payload)

        if payload is None:
            return json.dumps({"users": self.database["users"]})
        else:
            users = []

            for user in self.database["users"]:
                if user["name"] in payload["users"]:
                    users.append(user)

            return json.dumps({"users": sorted(users, key=lambda user: user["name"])})

    def post(self, url, payload=None):
        if payload != None:
            payload = json.loads(payload)

        if url == "/add":
            user_name = payload["user"]

            new_user = {
                "name": user_name,
                "owes": {},
                "owed_by": {},
                "balance": 0.0
            }

            self.database["users"].append(new_user)
            return json.dumps(new_user)

        if url == "/iou":
            for user in self.database["users"]:
                if user["name"] == payload["lender"]:
                    lender = user

            for user in self.database["users"]:
                if user["name"] == payload["borrower"]:
                    borrower = user

            amount = payload["amount"]

            if borrower["name"] in lender["owes"]:
                old_amount = lender["owes"][borrower["name"]]
                difference = amount - old_amount

                del lender["owes"][borrower["name"]]
                del borrower["owed_by"][lender["name"]]

                remaining_debt = abs(difference)

                if difference > 0:
                    lender["owed_by"][borrower["name"]] = difference
                    borrower["owes"][lender["name"]] = difference
                elif difference < 0:
                    lender["owes"][borrower["name"]] = remaining_debt
                    borrower["owed_by"][lender["name"]] = remaining_debt

                lender["balance"] += amount
                borrower["balance"] -= amount

            else:
                lender["owed_by"][borrower["name"]] = amount
                borrower["owes"][lender["name"]] = amount

                lender["balance"] += amount
                borrower["balance"] -= amount

            users = []

            users.append(lender)
            users.append(borrower)

            return json.dumps({"users": sorted(users, key=lambda user: user["name"])})