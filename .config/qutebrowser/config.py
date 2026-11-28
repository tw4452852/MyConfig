config.load_autoconfig()

c.tabs.select_on_remove = "last-used"
c.tabs.background = False
c.tabs.position = "bottom"

config.bind(',k', 'spawn --userscript qute-pass-with-fallback --dmenu-invocation="gt -p fzf"')
config.bind('aa', 'spawn gt def {primary}')
config.bind('<Ctrl-n>', 'completion-item-focus next', mode='command')
config.bind('<Ctrl-p>', 'completion-item-focus prev', mode='command')
config.bind('<F12>', 'config-cycle --temp --print content.user_stylesheets ["user.css"] []')
config.bind('<F1>', 'config-cycle --temp --print content.proxy socks://127.0.0.1:7891 system')
config.bind(',,', 'spawn --userscript offpunk')

from qutebrowser.api import interceptor
from qutebrowser.utils import message

def intercept_request(info: interceptor.Request):
    url = info.request_url
    requester = info.first_party_url
    if url.path().lower().endswith(".m3u8"):
        # Shows a popup in the statusbar AND logs it internally
        message.info(f"mpv --http-header-fields=\"Referer: {requester.toString()}\" {url.toString()}")

interceptor.register(intercept_request)

