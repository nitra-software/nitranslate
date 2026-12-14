import wx
from pyperclip import copy
import requests
from urllib.parse import quote

# Same "unofficial" endpoint used by Google Translate's official app/extension
# (and by translators.zip). It is not HTML scraping, so it is not blocked by the
# same anti-bot filter that hits deep_translator.
API_KEY = "AIzaSyDLEeFI5OtFBwYBIoK_jj5m32rZK5CkCXA"
TRANSLATE_URL = "https://translate-pa.googleapis.com/v1/translate"

HEADERS = {
	"Content-Type": "application/json+protobuf",
	"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:125.0) Gecko/20100101 Firefox/125.0",
}

session = requests.Session()
session.headers.update(HEADERS)
# Kept for compatibility, in case something else in the project still expects
# to get a "patched" requests.Session().
requests.Session = lambda: session

result = ""


def translate(source, target, text):
	global result
	try:
		# quote() is essential here: text may contain spaces, "&", "%", accents,
		# etc., and if they are put into the URL as-is they break the request
		# (or silently change the other parameters).
		texto_codificado = quote(text)
		url = (f"{TRANSLATE_URL}?params.client=gtx&query.source_language={source}&query.target_language={target}&query.text={texto_codificado}&key={API_KEY}&data_types=TRANSLATION&data_types=SENTENCE_SPLITS")
		response = session.get(url, timeout=15)
		response.raise_for_status()
		data = response.json()
		sentences = data[1] if len(data) > 1 else None
		if sentences:
			result = "".join(
				sentence[0] for sentence in sentences if sentence and sentence[0]
			)
		else:
			result = data[0] or ""
		copy(result)
		wx.MessageBox("The text was translated successfully. The translation was copied to the clipboard and is the following: {}".format(result), "Translation successful")
	except Exception:
		wx.MessageBox("An error occurred while translating. Check your Internet connection and try again", "Error")
