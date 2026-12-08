class RestAPI:
    def __init__(self, database=None):
        pass

    def get(self, url, payload=None):
        pass

    def post(self, url, payload=None):
        pass

import json


class RestAPI:
    def __init__(self, database=None):
        self.users = {}
        for user in (database or {}).get("users", []):
            self.users[user["name"]] = {
                "name": user["name"],
                "owes": dict(user.get("owes", {})),
                "owed_by": dict(user.get("owed_by", {})),
            }

    def get(self, url, payload=None):
        if url != "/users":
            raise ValueError("unknown GET resource: " + url)

        if payload:
            names = json.loads(payload).get("users", [])
            selected = [n for n in names if n in self.users]
        else:
            selected = list(self.users)

        return json.dumps({"users": [self._view(n) for n in sorted(selected)]})

    def post(self, url, payload=None):
        data = json.loads(payload) if payload else {}

        if url == "/add":
            name = data["user"]
            if name in self.users:
                raise ValueError("user already exists: " + name)
            self.users[name] = {"name": name, "owes": {}, "owed_by": {}}
            return json.dumps(self._view(name))

        if url == "/iou":
            lender, borrower = data["lender"], data["borrower"]
            amount = data["amount"]
            if lender not in self.users or borrower not in self.users:
                raise ValueError("unknown user in IOU")
            if amount <= 0:
                raise ValueError("amount must be greater than 0")
            self._record_iou(lender, borrower, amount)
            names = sorted([lender, borrower])
            return json.dumps({"users": [self._view(n) for n in names]})

        raise ValueError("unknown POST resource: " + url)

    def _record_iou(self, lender, borrower, amount):
        lender_user = self.users[lender]
        borrower_user = self.users[borrower]

        # If the lender already owes the borrower, net the debts first
        existing = lender_user["owes"].get(borrower, 0)
        if existing > 0:
            offset = min(existing, amount)
            self._adjust(lender_user["owes"], borrower, -offset)
            self._adjust(borrower_user["owed_by"], lender, -offset)
            amount -= offset

        # Whatever is left becomes new debt from borrower to lender
        if amount > 0:
            self._adjust(lender_user["owed_by"], borrower, amount)
            self._adjust(borrower_user["owes"], lender, amount)

    @staticmethod
    def _adjust(table, name, delta):
        value = table.get(name, 0) + delta
        if value == 0:
            table.pop(name, None)
        else:
            table[name] = value

    def _view(self, name):
        user = self.users[name]
        balance = sum(user["owed_by"].values()) - sum(user["owes"].values())
        return {
            "name": user["name"],
            "owes": dict(user["owes"]),
            "owed_by": dict(user["owed_by"]),
            "balance": balance,
        }