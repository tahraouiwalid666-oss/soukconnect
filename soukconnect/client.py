import re

EMAIL_REGEX = re.compile(
    r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$",
    re.IGNORECASE
)


class Client:

    def __init__(self, nom, email, ville, est_pro=False):
        if not nom.strip():
            raise ValueError("Le nom est obligatoire")

        if not EMAIL_REGEX.fullmatch(email):
            raise ValueError("Email invalide")

        self._nom = nom.strip()
        self._email = email.lower()
        self._ville = ville
        self._est_pro = est_pro

    @property
    def nom(self):
        return self._nom

    @property
    def email(self):
        return self._email

    @property
    def ville(self):
        return self._ville

    def est_pro(self):
        return self._est_pro

    def __eq__(self, autre):
        if not isinstance(autre, Client):
            return NotImplemented

        return self._email == autre._email

    def __hash__(self):
        return hash(self._email)