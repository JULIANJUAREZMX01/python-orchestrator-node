"""Social event listener — monitors Twitter, Slack, GitHub for events"""

from typing import List, Dict, Optional
from enum import Enum
from datetime import datetime
from loguru import logger


class EventSource(str, Enum):
    TWITTER = "twitter"
    SLACK = "slack"
    GITHUB = "github"
    HACKER_NEWS = "hacker_news"


class Event:
    """Represents a social event"""

    def __init__(
        self,
        source: EventSource,
        event_type: str,
        content: str,
        timestamp: datetime = None,
        metadata: Dict = None,
    ):
        self.source = source
        self.event_type = event_type
        self.content = content
        self.timestamp = timestamp or datetime.now()
        self.metadata = metadata or {}


class SocialListener:
    """Listens to social sources for events, trends, and alerts"""

    def __init__(self):
        self.logger = logger
        self.active_sources = set()
        self.event_queue: List[Event] = []

    async def start(self):
        """Start listening to all enabled sources"""
        self.logger.info("Starting social listener...")

        # TODO: Initialize Twitter stream
        # TODO: Initialize Slack listener
        # TODO: Initialize GitHub listener

    async def stop(self):
        """Stop listening"""
        self.logger.info("Stopping social listener...")

    async def enable_source(self, source: EventSource):
        """Enable a source"""
        self.active_sources.add(source)
        self.logger.info(f"Enabled {source}")

    async def disable_source(self, source: EventSource):
        """Disable a source"""
        self.active_sources.discard(source)
        self.logger.info(f"Disabled {source}")

    async def get_events(self, limit: int = 50) -> List[Event]:
        """Get recent events"""
        return self.event_queue[-limit:]

    async def filter_events(
        self,
        source: Optional[EventSource] = None,
        event_type: Optional[str] = None,
        since: Optional[datetime] = None,
    ) -> List[Event]:
        """Filter events by criteria"""
        events = self.event_queue

        if source:
            events = [e for e in events if e.source == source]

        if event_type:
            events = [e for e in events if e.event_type == event_type]

        if since:
            events = [e for e in events if e.timestamp >= since]

        return events
