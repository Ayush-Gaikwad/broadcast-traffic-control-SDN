
from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

def _handle_ConnectionUp(event):
    log.info("Switch %s has connected.", event.dpid)

def launch():
    core.openflow.addListenerByName("ConnectionUp", _handle_ConnectionUp)
