# 1. Using abc module:
# Create an abstract class Shape with area(), perimeter()
# Implement Circle, Rectangle, Triangle
# Demonstrate:
# why base class should NOT contain calculation logic
# what happens if a subclass fails to implement one of the methods

from abc import ABC,abstractmethod
class shape(ABC):
    @abstractmethod
    def area(self):
        print("area")
    @abstractmethod
    def perimeter(self):
        print("perimeter")
class circle(shape):
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        super().area()
        print(3.14*self.radius*self.radius)
    def perimeter(self):
        super().perimeter()
        print(2*3.14*self.radius)
class triangle(shape):
    def __init__(self,base,height):
        self.base=base
        self.height=height
    def area(self):
        super().area()
        print(1/2*self.base*self.height)
    def perimeter(self):
        super().perimeter()
        print(self.base+self.base+self.base)
class rectangle(shape):
    def __init__(self,len,width):
        self.len=len
        self.width=width
    def area(self):
        super().area()
        print(self.len*self.width)
    def perimeter(self):
        super().perimeter()
        print(2*(self.len*self.width))

c1=circle(4)
c1.area()
c1.perimeter()
c2=triangle(4,5)
c2.area()
c2.perimeter()
c3=rectangle(4,5)
c3.area()
c3.perimeter()

# 2. Design an abstract class PaymentGateway with:
# authenticate()
# pay(amount)
# refund(amount)
# Implement subclasses:
# UPIPayment
# CardPayment
# NetBankingPayment
# Show how abstraction helps your main program call payment methods without caring about the payment type.

from abc import ABC,abstractmethod
class PaymentGateway(ABC):
    @abstractmethod
    def authenticate(self):
        print("authenticate")
    @abstractmethod
    def pay(self,amount):
        print("pay")
    @abstractmethod
    def refund(self,amount):
        print("refund")
class UPIPayment(PaymentGateway):
    def authenticate(self):
        print("UPI Authentication successful")
    def pay(self, amount):
        print(f"Paid {amount} using UPI")
    def refund(self, amount):
        print(f"Refunded {amount} to UPI account")
class CardPayment(PaymentGateway):
    def authenticate(self):
        print("CardPayment authentication successful")
    def pay(self, amount):
        print(f"paid {amount} using CardPayment")
    def refund(self, amount):
        print(f"Refunded {amount} to CardPayment")
class NetBankingPayment(PaymentGateway):
    def authenticate(self):
        print("NetBankingPayment authentication successful")
    def pay(self,amount):
        print(f"Paid {amount} using NetBankingPayment")
    def refund(self, amount):
        print(f"Refunded {amount} to NetBankingPayment")
p1=UPIPayment()
p1.authenticate()
p1.pay(1000)
p1.refund(2000)
p2=CardPayment()
p2.authenticate()
p2.pay(10000)
p2.refund(100000)
p3=NetBankingPayment()
p3.authenticate()
p3.pay(100000)
p3.refund(100000)

# 3. Create:
# Abstract class VehicleControl with methods accelerate(), brake(), steer()
# Implement CarControl, BikeControl, TruckControl
# Demonstrate calling each through a single interface.

from abc import ABC,abstractmethod
class VechicleControl(ABC):
    @abstractmethod
    def accelerate(self):
        print("accelerate")
    @abstractmethod
    def brake(self):
        print("brake")
    @abstractmethod
    def steer(self):
        print("steer")
class Car(VechicleControl):
    def accelerate(self):
        print("Car accelerate")
    def brake(self):
        print("Car brake")
    def steer(self):
        print("Car steer")
class Bike(VechicleControl):
    def accelerate(self):
        print("Bike accelerate")
    def brake(self):
        print("Bike brake")
class GT650(Bike):
    def steer(self):
        print("Bike steer")
class Trunk(VechicleControl):
    def accelerate(self):
        print("Trunk accelerate")
    def brake(self):
        print("Trunk brake")
    def steer(self):
        print("Trunk steer")
v1=Car()
v1.accelerate()
v1.brake()
v1.steer()
v2=GT650()
v2.accelerate()
v2.brake()
v2.steer()
v3=Trunk()
v3.accelerate()
v3.brake()
v3.steer()

# 4. Create an abstract class DatabaseDriver with:
# connect(), execute(query), close()
# Implement concrete drivers:
# MySQLDriver, PostgresDriver, SQLiteDriver
# Show how abstraction helps switch databases without rewriting main code.

from abc import ABC,abstractmethod
class DatabaseDriver(ABC):
    @abstractmethod
    def connect(self):
        print("Database connection successful")
    @abstractmethod
    def execute(self,query):
        print("Database execute successful")
    @abstractmethod
    def close(self):
        print("Database closed")
class MySQL(DatabaseDriver):
    def connect(self):
        print("MySQL connection successful")
    def execute(self,query):
        print(f"MySQL execute successful: {query}")
    def close(self):
        print("MySQL closed")
class Postgres(DatabaseDriver):
    def connect(self):
        print("Postgres connection successful")
    def execute(self,query):
        print(f"Postgres execute successful: {query}")
    def close(self):
        print("Postgres closed")
class SQLite(DatabaseDriver):
    def connect(self):
        print("SQLite connection successful")
    def execute(self,query):
        print(f"SQLite execute successful: {query}")
    def close(self):
        print("SQLite closed")
query = "SELECT * FROM students"
d1=MySQL()
d1.connect()
d1.execute(query)
d1.close()
d2=Postgres()
d2.connect()
d2.execute(query)
d2.close()
d3=SQLite()
d3.connect()
d3.execute(query)
d3.close()

# 5. Design a class ReportGenerator (abstract) with:
# load_data(), process(), export()
# Implement:
# PDFReport, ExcelReport
# Demonstrate how abstraction enforces a multi-step structure.

from abc import ABC,abstractmethod
class ReportGenerator(ABC):
    @abstractmethod
    def load(self):
        print("Load data successful")
    @abstractmethod
    def process(self):
        print("Process data successful")
    @abstractmethod
    def export(self):
        print("Export data successful")
class PDFReport(ReportGenerator):
    def load(self):
        print("PDF load data is successful")
    def process(self):
        print("PDF process data is successful")
    def export(self):
        print("PDF export data is successful")
class ExcelReport(ReportGenerator):
    def load(self):
        print("Excel load data is successful")
    def process(self):
        print("Excel process data is successful")
    def export(self):
        print("Excel export data is successful")
r1=PDFReport()
r1.load()
r1.process()
r1.export()
r2=ExcelReport()
r2.load()
r2.process()
r2.export()


# 6. Create an abstract class RobotCommand with:
# execute(), undo()
# Implement:
# PickCommand, PlaceCommand, MoveCommand
# Demonstrate how abstraction cleanly represents commands without revealing details.

from abc import ABC,abstractmethod
class RobotCommander(ABC):
    @abstractmethod
    def execute(self):
        print("RobotCommander execute successful")
    @abstractmethod
    def undo(self):
        print("RobotCommander undo successful")
class PickCommand(RobotCommander):
    def execute(self):
        print("PickCommand execute successful")
    def undo(self):
        print("PickCommand undo successful")
class PlaceCommand(RobotCommander):
    def execute(self):
        print("PlaceCommand execute successful")
    def undo(self):
        print("PlaceCommand undo successful")
class MoveCommand(RobotCommander):
    def execute(self):
        print("MoveCommand execute successful")
    def undo(self):
        print("MoveCommand undo successful")
r1=PickCommand()
r1.execute()
r1.undo()
r2=PlaceCommand()
r2.execute()
r2.undo()
r3=MoveCommand()
r3.execute()
r3.undo()

# 7. Create an abstract class MLModel with:
# train(data), predict(x), evaluate(test_set)
# Implement models:
# LinearRegressionModel- some different logic
# DecisionTreeModel – some logic
# Show how a generic training loop works for any model without caring about details.

from abc import ABC, abstractmethod
class MLModel(ABC):
    @abstractmethod
    def train(self, data):
        pass
    @abstractmethod
    def predict(self, x):
        pass
    @abstractmethod
    def evaluate(self, test_set):
        pass
class LinearRegressionModel(MLModel):
    def train(self, data):
        print("Training Linear Regression Model with numerical data...")
    def predict(self,x):
        print(f"Linear Regression Prediction for {x}: {x * 2}")
    def evaluate(self, test_set):
        print("Evaluating Linear Regression Model...")
        print("Accuracy: 85%")
class DecisionTreeModel(MLModel):
    def train(self, data):
        print("Training Decision Tree Model using tree splitting logic...")
    def predict(self, x):
        print(f"Decision Tree Prediction for {x}: Class A")
    def evaluate(self, test_set):
        print("Evaluating Decision Tree Model...")
        print("Accuracy: 92%")
m1=LinearRegressionModel()
m1.train(89)
m1.predict(1)
m1.evaluate(65)
m2=DecisionTreeModel()
m2.train(69)
m2.predict(2)
m2.evaluate(65)

# 8. Design a system without abstraction first:
# Write separate functions for EmailSender, SMSSender, PushSender
# Show how the main program becomes a mess with constant if/else.
# Then:
# Redesign using an abstract base class Notifier.


class sender:
    def send_email(message):
        print(f"Sending EMAIL: {message}")
    def send_sms(message):
        print(f"Sending SMS: {message}")
    def send_push(message):
        print(f"Sending PUSH notification: {message}")

    notification_type = "sms"
    message = "Your order has been shipped!"
    if notification_type == "email":
        send_email(message)
    elif notification_type == "sms":
        send_sms(message)
    elif notification_type == "push":
        send_push(message)
    else:
        print("Invalid notification type")
from abc import ABC, abstractmethod
class Notifier(ABC):
    @abstractmethod
    def send(self, message):
        pass
class EmailSender(Notifier):
    def send(self, message):
        print(f"Sending EMAIL: {message}")
class SMSSender(Notifier):
    def send(self, message):
        print(f"Sending SMS: {message}")
class PushSender(Notifier):
    def send(self, message):
        print(f"Sending PUSH notification: {message}")
def notify_user(notifier, message):
    notifier.send(message)
email = EmailSender()
sms = SMSSender()
push = PushSender()
notify_user(email, "Welcome User!")
notify_user(sms, "OTP: 4567")
notify_user(push, "New Message Received")

# 9. Create an abstract MediaPlayer with:
# load(), play(), stop()
# Implement:
# MP3Player, WAVPlayer, AACPlayer
# Demonstrate calling each via a unified interface.

from abc import ABC, abstractmethod
class MediaPlayer(ABC):
    @abstractmethod
    def load(self, file):
        pass
    @abstractmethod
    def play(self):
        pass
    @abstractmethod
    def stop(self):
        pass
class MP3Player(MediaPlayer):
    def load(self, file):
        self.file = file
        print(f"MP3 file loaded: {file}")
    def play(self):
        print(f"Playing MP3 file: {self.file}")
    def stop(self):
        print("MP3 playback stopped")
class WAVPlayer(MediaPlayer):
    def load(self, file):
        self.file = file
        print(f"WAV file loaded: {file}")
    def play(self):
        print(f"Playing WAV file: {self.file}")
    def stop(self):
        print("WAV playback stopped")
class AACPlayer(MediaPlayer):
    def load(self, file):
        self.file = file
        print(f"AAC file loaded: {file}")
    def play(self):
        print(f"Playing AAC file: {self.file}")
    def stop(self):
        print("AAC playback stopped")
m1=MP3Player()
m1.load("song")
m1.play()
m1.stop()
m2=WAVPlayer()
m2.load("audio")
m2.play()
m2.stop()
m3=AACPlayer()
m3.load("audio1")
m3.play()
m3.stop()

# 10. Design:
# Abstract base class Sensor with functions read_value() and calibrate()
# Subclasses: TemperatureSensor, PressureSensor, HumiditySensor
#Encapsulate:
# internal raw sensor readings
# calibration factor
# Hide all raw operations and allow only a public, clean get_reading() method.
from abc import ABC, abstractmethod
class Sensor(ABC):
    @abstractmethod
    def read_value(self):
        pass
    @abstractmethod
    def calibrate(self, factor):
        pass
    def get_reading(self):
        raw = self.read_value()
        return raw * self._calibration_factor
class TemperatureSensor(Sensor):
    def __init__(self):
        self._raw_value = 25.0
        self._calibration_factor = 1.0
    def read_value(self):
        return self._raw_value
    def calibrate(self, factor):
        self._calibration_factor = factor
class PressureSensor(Sensor):
    def __init__(self):
        self._raw_value = 101.3
        self._calibration_factor = 1.0
    def read_value(self):
        return self._raw_value
    def calibrate(self, factor):
        self._calibration_factor = factor
class HumiditySensor(Sensor):
    def __init__(self):
        self._raw_value = 60.0
        self._calibration_factor = 1.0
    def read_value(self):
        return self._raw_value
    def calibrate(self, factor):
        self._calibration_factor = factor

temp = TemperatureSensor()
press = PressureSensor()
humid = HumiditySensor()

temp.calibrate(1.1)
press.calibrate(0.95)
humid.calibrate(1.2)

print("Temperature Reading:", temp.get_reading())
print("Pressure Reading:", press.get_reading())
print("Humidity Reading:", humid.get_reading())