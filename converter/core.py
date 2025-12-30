# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import urllib.parse

class UrlTool:
    @staticmethod
    def encode(text):
        return urllib.parse.quote(text)

    @staticmethod
    def decode(text):
        return urllib.parse.unquote(text)

    @staticmethod
    def encode_plus(text):
        # Encodes spaces as +
        return urllib.parse.quote_plus(text)

    @staticmethod
    def decode_plus(text):
        return urllib.parse.unquote_plus(text)

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
