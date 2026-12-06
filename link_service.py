import secrets
from link_validation import validate_alias, validate_url

class LinkService:
    def __init__(self, store):
        self.store = store
    def create(self, url, alias=None):
        url = validate_url(url)
        if alias is not None:
            alias = validate_alias(alias)
            if not self.store.add(alias,url):
                raise FileExistsError("Alias already exists")
            return alias
        for _ in range(10):
            candidate = secrets.token_hex(4)
            if self.store.add(candidate,url):
                return candidate
        raise RuntimeError("Could not allocate alias")
