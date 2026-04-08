
from mininet.topo import Topo
from mininet.net import Mininet
from mininet.node import RemoteController
from mininet.cli import CLI
from mininet.link import TCLink

class TreeTopo(Topo):
    def build(self):
        s1 = self.addSwitch('s1')
        s2 = self.addSwitch('s2')
        s3 = self.addSwitch('s3')

        h1 = self.addHost('h1')
        h2 = self.addHost('h2')
        h3 = self.addHost('h3')
        h4 = self.addHost('h4')

        self.addLink(s1, s2)
        self.addLink(s1, s3)

        self.addLink(s2, h1)
        self.addLink(s2, h2)

        self.addLink(s3, h3)
        self.addLink(s3, h4)

if __name__ == '__main__':
    topo = TreeTopo()
    net = Mininet(topo=topo, controller=RemoteController, link=TCLink)
    net.start()
    print("Network Started")
    CLI(net)
    net.stop()
