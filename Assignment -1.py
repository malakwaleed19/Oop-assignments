# Classes
import copy


# Create Class: DeliveryAddress
class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.City = city
        self.Street = street
        self.BuildingNumber = building_number

    def GetFullAddress(self):
        return f"{self.BuildingNumber} {self.Street}, {self.City}"


# Create Class: Shipment
class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        # private fields
        self.__tracking_code = tracking_code
        self.__description = ""
        self.__weight = 0.0
        self.__delivery_fee = delivery_fee
        # go through the properties so validation is applied
        self.Description = description
        self.Weight = weight
        self.Destination = destination

    # TrackingCode: read-only from outside
    @property
    def TrackingCode(self):
        return self.__tracking_code

    # Description: read/write with validation
    @property
    def Description(self):
        return self.__description

    @Description.setter
    def Description(self, value):
        if value is None or value.strip() == "":
            raise ValueError("Description cannot be empty.")
        self.__description = value

    # Weight: read/write with validation
    @property
    def Weight(self):
        return self.__weight

    @Weight.setter
    def Weight(self, value):
        if value <= 0:
            raise ValueError("Weight must be greater than 0.")
        self.__weight = value

    # DeliveryFee: public getter, private setter (no public setter exposed)
    @property
    def DeliveryFee(self):
        return self.__delivery_fee

    # EstimatedCost: calculated property
    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5)

    def UpdateDeliveryFee(self, new_fee):
        if new_fee > 0:
            self.__delivery_fee = new_fee

    def PrintShipment(self):
        print(f"Tracking Code  : {self.TrackingCode}")
        print(f"Description    : {self.Description}")
        print(f"Weight         : {self.Weight}")
        print(f"Delivery Fee   : {self.DeliveryFee}")
        print(f"Destination    : {self.Destination.GetFullAddress()}")
        print(f"Estimated Cost : {self.EstimatedCost}")


# Create Class: DeliveryCenter
class DeliveryCenter:
    CAPACITY = 10

    def __init__(self):
        self.__shipments = [None] * DeliveryCenter.CAPACITY

    # Indexer: get (None if invalid index)
    def __getitem__(self, index):
        if 0 <= index < DeliveryCenter.CAPACITY:
            return self.__shipments[index]
        return None

    # Indexer: set (does nothing if invalid index)
    def __setitem__(self, index, shipment):
        if 0 <= index < DeliveryCenter.CAPACITY:
            self.__shipments[index] = shipment

    def AddShipment(self, shipment):
        for i in range(DeliveryCenter.CAPACITY):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False


# Helpers for reading valid input
def read_number(prompt, cast, must_be_positive=True):
    while True:
        try:
            value = cast(input(prompt))
            if must_be_positive and value <= 0:
                print("Value must be greater than 0.")
                continue
            return value
        except ValueError:
            print("Invalid number, try again.")


def read_shipment(n):
    print(f"\n--- Shipment {n} ---")
    code = input("Tracking code: ").strip()
    while True:
        try:
            description = input("Description: ")
            weight = read_number("Weight: ", float)
            # build the object so validation runs; retry on error
            fee = read_number("Delivery fee: ", float)
            city = input("City: ")
            street = input("Street: ")
            building = read_number("Building number: ", int)
            address = DeliveryAddress(city, street, building)
            return Shipment(code, description, weight, fee, address)
        except ValueError as e:
            print(f"Error: {e} Please re-enter the shipment details.")


# main
def main():
    # Console Application Code
    center = DeliveryCenter()

    for i in range(1, 4):
        shipment = read_shipment(i)
        center.AddShipment(shipment)

    print("\n===== All Shipments =====")
    for i in range(3):
        print(f"\nShipment at index {i}:")
        center[i].PrintShipment()

    print("\n===== Search =====")
    code = input("Enter a tracking code: ").strip()
    found = None
    for i in range(DeliveryCenter.CAPACITY):
        s = center[i]
        if s is not None and s.TrackingCode == code:
            found = s
            break
    if found is not None:
        found.PrintShipment()
    else:
        print("Shipment not found.")

    print("\n===== DeliveryAddress Copy Demo =====")
    original = DeliveryAddress("Cairo", "Tahrir Street", 10)
    duplicate = copy.copy(original)  # independent copy (value-like behavior)
    duplicate.City = "Alexandria"
    duplicate.Street = "Corniche Road"
    duplicate.BuildingNumber = 25
    print("Original:", original.GetFullAddress())
    print("Copy    :", duplicate.GetFullAddress())


main()
