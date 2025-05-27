from twisted.internet.protocol import Protocol

class KafkaProtocol(Protocol):
    def dataReceived(self, data: bytes):
        self.transport.write(data)  # >I, 4 and <I, 7