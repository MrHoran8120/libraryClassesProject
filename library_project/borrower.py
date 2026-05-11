class Borrower:

    def __init__(self, borrower_id, name):

        self.borrower_id = borrower_id
        self.name = name

    def to_dict(self):

        return {
            "borrower_id": self.borrower_id,
            "name": self.name
        }

    def load_borrower(self, data):

        self.borrower_id = data["borrower_id"]
        self.name = data["name"]