from enum import Enum


class ResourceTypes(str, Enum):
    ARTICLE = "article"
    VIDEO = "video"
    PODCAST = "podcast"
    BOOK = "book"


class AttachedTypes(str, Enum):
    NOTE = "note"
    TOPIC = "topic"
