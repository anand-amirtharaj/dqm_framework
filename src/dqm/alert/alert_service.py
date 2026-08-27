class AlertService:

    def send(
        self,
        recipients,
        subject,
        body
    ):

        if not recipients:
            return

        # Replace this implementation with
        # the approved enterprise email service.

        print(
            "[DQM ALERT]"
        )

        print(
            f"Recipients: {recipients}"
        )

        print(
            f"Subject: {subject}"
        )

        print(
            f"Body: {body}"
        )