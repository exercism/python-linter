import json

class User():
    name: str
    owes: dict
    owed_by: dict
    balance: float

    def __init__(self, user_dict):
        self.name = user_dict.get('name')
        self.owes = user_dict.get('owes', {})
        self.owed_by = user_dict.get('owed_by', {})
        self.balance = user_dict.get('balance', 0.0)

    def __dict__(self):
        return {
            "name": self.name,
            "owes": self.owes,
            "owed_by": self.owed_by,
            "balance": self.balance
        }

    def update_balances(self, amount, user_name):
        amount_owed = self.owes.get(user_name, 0.0)
        amount_owed_by = self.owed_by.get(user_name, 0.0)
        final_debt = amount_owed - amount_owed_by - amount
        if user_name in self.owes:
            self.owes.pop(user_name)
        if user_name in self.owed_by:
            self.owed_by.pop(user_name)
        if final_debt > 0:
            self.owes[user_name] = abs(final_debt)
        elif final_debt < 0:
            self.owed_by[user_name] = abs(final_debt)
        self.balance += amount
   

    def send_money(self, send_to: "User", amount: float):
        # if 0 <= self.balance < amount:
        #    raise UnsufficientBalance()
        # if send_to.balance < 0:
        #    raise UnsufficientBalance()
        self.update_balances(amount, send_to.name)
        send_to.update_balances(-amount, self.name)

class UnsufficientBalance(Exception):
    pass

class UserExistsException(Exception):
    pass

class UserDoesNotExistException(Exception):
    pass

class UserDatabase:

    users: dict

    def __init__(self, database):
        users_in_db = database.get("users") if database else {}
        self.users = {}
        for user_dict in users_in_db:
            self.add_user(User(user_dict))

    def get_user_by_name(self, name: str):
        return self.users.get(name)

    def get_users_by_name(self, names: list[str]):
        result = [self.get_user_by_name(name) for name in names]
        result = [user for user in result if user is not None]
        result.sort(key=lambda x: x.name)
        return [res.__dict__() for res in result]

    def add_user(self, user: User):
        if self.users.get(user.name):
            raise UserExistsException(user.name)
        self.users[user.name] = user

    def process_iou(self, lender_name: str, borrower_name: str, amount: float):
        borrower = self.get_user_by_name(borrower_name)
        lender = self.get_user_by_name(lender_name)
        if not (borrower and lender):
            raise UserDoesNotExistException()
        lender.send_money(borrower, amount)


class JsonResponse:
    data: dict
    
    def __init__(self, response_data):
        self.data = json.dumps(response_data)

    def __str__(self):
        return self.data


class Json404Response(JsonResponse):

    def __init__(self):
        super().__init__({"error": 404})


class RestAPI:
    user_db: UserDatabase
    def __init__(self, database=None):
        self.user_db = UserDatabase(database)
        pass

    def get_users(self, asked_names):
        users_result = self.user_db.get_users_by_name(asked_names)
        return str(JsonResponse({
            "users": users_result
        }))

    def get(self, url, payload=None):
        if url and url.strip("/") == "users":
            try:
                parsed_payload = json.loads(payload) if payload else {}
            except json.JSONDecodeError:
                return str(Json404Response())
            asked_names = parsed_payload.get("users", [])
            return self.get_users(asked_names)
        return str(Json404Response())

    def post(self, url, payload=None):
        payload_data = None
        if payload:
            try:
                payload_data = json.loads(payload)
            except json.JSONDecodeError:
                return str(JsonResponse({
                    "status": 400,
                    "error": "Invalid payload"
                }))
        if not payload_data:
            return str(JsonResponse({
                "status": 404,
                "error": "No payload data"
            }))
        if url and url.strip("/") == "add":
            user_to_add = payload_data["user"]
            if user_to_add:
                user_obj = User({'name': user_to_add})
                try:
                    self.user_db.add_user(user_obj)
                except UserExistsException:
                    return str(JsonResponse({
                        "error": 400,
                        "message": "User already exists"
                    }))
                return str(JsonResponse(user_obj.__dict__()))
        if url and url.strip("/") == "iou":
            borrower = payload_data.get("borrower")
            lender = payload_data.get("lender")
            amount = payload_data.get("amount")
            if not (borrower and lender and amount):
                return str(JsonResponse({"error": "Invalid payload"}))
            try:
                self.user_db.process_iou(lender, borrower, amount)
            except UserDoesNotExistException:
                return str(JsonResponse({"error": "Does not exist"}))
            except UnsufficientBalance:
                return str(JsonResponse({"error": "Unsufficient balance"}))
            # Todo check that the payload is correct
            return self.get_users([payload_data["lender"], payload_data["borrower"]])
        pass
