from typing import Literal, TypedDict


class PhoneSpecs(TypedDict):
    processor: str
    display: str
    ramStorage: str
    battery: str
    camera: str
    weight: str
    thickness: str
    os: str


class ProConItem(TypedDict):
    title: str
    desc: str


class ControversyItem(TypedDict):
    title: str
    desc: str
    severity: Literal["high", "medium", "low"]


class PhoneSpec(TypedDict):
    id: str
    name: str
    brand: Literal["Apple", "Samsung", "Google", "Other"]
    releaseDate: str
    price: str
    image: str
    specs: PhoneSpecs
    pros: list[ProConItem]
    cons: list[ProConItem]
    controversies: list[ControversyItem]


class ChatMessage(TypedDict):
    sender: Literal["user", "bot"]
    text: str
    timestamp: str
