import json


class RestAPI:
    def __init__(self, database=None):
        if database is None:
            database = {"users": []}

        self.users = {
            user["name"]: {
                "name": user["name"],
                "owes": user["owes"].copy(),
                "owed_by": user["owed_by"].copy(),
                "balance": user["balance"]
            }
            for user in database["users"]
        }

    def get(self, url, payload=None):
        if url == "/users":
            if payload is None:
                names = sorted(self.users.keys())
            else:
                data = json.loads(payload)
                names = sorted(data["users"])

            return json.dumps({
                "users": [self.users[name] for name in names]
            })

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

            self.users[name] = user

            return json.dumps(user)

        if url == "/iou":
            lender = data["lender"]
            borrower = data["borrower"]
            amount = data["amount"]

            lender_user = self.users[lender]
            borrower_user = self.users[borrower]

            # Calculate existing debt between the two users
            current_debt = (
                borrower_user["owes"].get(lender, 0)
                - borrower_user["owed_by"].get(lender, 0)
            )

            new_debt = current_debt + amount

            # Remove old debt records
            borrower_user["owes"].pop(lender, None)
            borrower_user["owed_by"].pop(lender, None)

            lender_user["owes"].pop(borrower, None)
            lender_user["owed_by"].pop(borrower, None)

            # Update debt records
            if new_debt > 0:
                borrower_user["owes"][lender] = new_debt
                lender_user["owed_by"][borrower] = new_debt

            elif new_debt < 0:
                borrower_user["owed_by"][lender] = -new_debt
                lender_user["owes"][borrower] = -new_debt

            # Update balances
            borrower_user["balance"] = (
                sum(borrower_user["owed_by"].values())
                - sum(borrower_user["owes"].values())
            )

            lender_user["balance"] = (
                sum(lender_user["owed_by"].values())
                - sum(lender_user["owes"].values())
            )

            return json.dumps({
                "users": sorted(
                    [lender_user, borrower_user],
                    key=lambda user: user["name"]
                )
            })