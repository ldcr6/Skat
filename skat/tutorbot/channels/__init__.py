"""Chat channels module with plugin architecture."""

from skat.tutorbot.channels.base import BaseChannel
from skat.tutorbot.channels.manager import ChannelManager

__all__ = ["BaseChannel", "ChannelManager"]
