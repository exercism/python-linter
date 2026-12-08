
import json


class RestAPI:
    def __init__(self, database=None):
        self.database = database if database is not None else {"users": []}

    def get(self, url, payload=None):
        if url == "/users":
            users = self.database["users"]

            if payload is not None:
                data = json.loads(payload)
                names = data.get("users", [])
                users = [
                    user for user in users
                    if user["name"] in names
                ]

            users = sorted(users, key=lambda user: user["name"])

            return json.dumps({"users": users})

    def post(self, url, payload=None):
        data = json.loads(payload)

        if url == "/add":
            name = data["user"]

            user = {
                "name": name,
                "owes": {},
                "owed_by": {},
                "balance": 0.0
            }

            self.database["users"].append(user)

            return json.dumps(user)

        if url == "/iou":
            lender_name = data["lender"]
            borrower_name = data["borrower"]
            amount = data["amount"]

            users = self.database["users"]

            lender = next(
                user for user in users
                if user["name"] == lender_name
            )

            borrower = next(
                user for user in users
                if user["name"] == borrower_name
            )

            # Update balances
            lender["balance"] += amount
            borrower["balance"] -= amount

            # Check if the lender already owes the borrower
            existing = lender["owes"].get(borrower_name, 0)

            if existing > amount:
                remaining = existing - amount

                lender["owes"][borrower_name] = remaining
                borrower["owed_by"][lender_name] = remaining

            elif existing < amount:
                remaining = amount - existing

                lender["owes"].pop(borrower_name, None)
                borrower["owed_by"].pop(lender_name, None)

                borrower["owes"][lender_name] = (
                    borrower["owes"].get(lender_name, 0) + remaining
                )

                lender["owed_by"][borrower_name] = (
                    lender["owed_by"].get(borrower_name, 0) + remaining
                )

            else:
                lender["owes"].pop(borrower_name, None)
                borrower["owed_by"].pop(lender_name, None)

            result = sorted(
                [lender, borrower],
                key=lambda user: user["name"]
            )

            return json.dumps({"users": result})
