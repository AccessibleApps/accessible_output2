from __future__ import absolute_import
import ctypes

from .base import Output


class DSR(Output):
    """Supports the DSR (Demirolcen Screen Reader) screen reader

    Uses DSR's client API (https://dsr.demirolcen.net/sdk/client-api).
    The SDK ships both DLLs as dsrControllerClient.dll in x86 and x64
    folders; they are bundled here as dsrControllerClient32.dll and
    dsrControllerClient64.dll, like NVDA's. The SDK's MIT license is in
    lib/dsrControllerClient-LICENSE.txt.
    """

    name = "DSR"
    lib32 = "dsrControllerClient32.dll"
    lib64 = "dsrControllerClient64.dll"
    argtypes = {
        "dsrController_brailleMessage": (ctypes.c_wchar_p,),
        "dsrController_speakText": (ctypes.c_wchar_p, ctypes.c_int),
    }

    def is_active(self):
        try:
            return self.lib.dsrController_testIfRunning() == 0
        except Exception:
            return False

    def braille(self, text, **options):
        self.lib.dsrController_brailleMessage(text)

    def speak(self, text, interrupt=False):
        # Unlike NVDA's speakText, DSR's takes the interrupt flag itself.
        self.lib.dsrController_speakText(text, 1 if interrupt else 0)

    def silence(self):
        self.lib.dsrController_cancelSpeech()


output_class = DSR
