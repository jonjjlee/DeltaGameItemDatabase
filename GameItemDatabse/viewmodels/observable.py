"""
helps tkinter to be used in mvvm
"""
from typing import Callable, List


class Observable:
    def __init__(self):
        self._subscribers: List[Callable] = []

    def subscribe(self, callback: Callable) -> None:
        self._subscribers.append(callback)

    def unsubscribe(self, callback: Callable) -> None:
        if callback in self._subscribers:
            self._subscribers.remove(callback)

    def notify(self, *args, **kwargs) -> None:
        # copy the list in case a callback subscribes/unsubscribes during notify
        for callback in list(self._subscribers):
            try:
                callback(*args, **kwargs)
            except Exception as e:
                # A single dead/stale subscriber (e.g. a View whose widgets
                # were destroyed but never unsubscribed) must not prevent
                # every other subscriber from receiving this update.
                print(f"Observable: subscriber {callback!r} raised {e!r} - skipping it")