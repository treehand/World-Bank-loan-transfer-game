class LoanApplication:
    def __init__(self, application_id, country, amount_required):
        self.application_id = application_id
        self.country = country
        self.amount_required = amount_required
        self.status = "pending"

    def submit_application(self):
        print(f"Loan Application {self.application_id} submitted by {self.country} for {self.amount_required}")
        return self


class LoanApproval:
    def __init__(self):
        self.loan_applications = []
        self.loan_approvals = []

    def register_applications(self, applications):
        self.loan_applications.append(applications)
        print(f"Application {applications.application_id} registered.")

    def calculate_required_amount(self, applications):
        return applications.amount_required

    def check_funds(self, treasury, amount):
        if treasury.funds >= amount:
            print(f"Funds available for loan: {treasury.funds}. Required amount: {amount}")
            return True
        print(f"Insufficient funds for loan: {treasury.funds}")
        return False

    def approve_application(self, application, treasury, notification_service):
        amount = self.calculate_required_amount(application)
        if self.check_funds(treasury, amount):
            treasury.transfer_funds(amount, notification_service)
            notification_service.send_notification(
                f"Loan approved for {application.country}. Amount: {application.amount_required}"
            )
            application.status = "approved"
            self.loan_applications.append(application)
            print(f"Congratulations, Application {application.application_id} approved.")
        else:
            application.status = "rejected"
            print(f"That's preposterous, Application {application.application_id} rejected.")


class Treasury:
    def __init__(self, initial_funds):
        self.funds = initial_funds

    def notify_treasury(self, message):
        print(f"Treasury notification: {message}")

    def transfer_funds(self, amount, notification_service):
        if self.funds >= amount:
            self.funds -= amount
            notification_service.send_notification(
                f"Amount transferred: {amount}. Remaining funds: {self.funds}"
            )
        else:
            notification_service.send_notification(
                f"Failed to transfer funds: {amount}. Insufficient funds."
            )

class NotificationService:
    def send_notification(self, message):
        print(f"Notification sent: {message}")


if __name__ == "__main__":
    treasury = Treasury(initial_funds=100000000000)
    loan_system = LoanApproval()
    notification_service = NotificationService()

    app1 = LoanApplication(application_id="0", country="US", amount_required=10000000000)
    app2 = LoanApplication(application_id="1", country="Transylvania", amount_required=100000000)
    app3 = LoanApplication(application_id="2", country="Easter", amount_required=250000000)

    loan_system.register_applications(app1.submit_application())
    loan_system.register_applications(app2.submit_application())
    loan_system.register_applications(app3.submit_application())

    loan_system.approve_application(app1.submit_application(), treasury, notification_service)
    loan_system.approve_application(app2.submit_application(), treasury, notification_service)
    loan_system.approve_application(app3.submit_application(), treasury, notification_service)
