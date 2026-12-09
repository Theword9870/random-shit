from enum import Enum, IntEnum

class Trit(IntEnum):
    FALSE = -1
    NEUTRAL = 0
    TRUE = 1

    @classmethod
    def _to_trit(cls, other):
        if isinstance(other, cls):
            return other
        if other is True:
            return cls.TRUE
        if other is False:
            return cls.FALSE
        if other is None:
            return cls.NEUTRAL
        return None

    def __invert__(self):
        return Trit(-self.value)

    def __and__(self, other):
        other_trit = self._to_trit(other)
        if other_trit is None:
            return NotImplemented
        return Trit(min(self.value, other_trit.value))

    def __rand__(self, other):
        return self.__and__(other)

    def __or__(self, other):
        other_trit = self._to_trit(other)
        if other_trit is None:
            return NotImplemented
        return Trit(max(self.value, other_trit.value))

    def __ror__(self, other):
        return self.__or__(other)

    def __eq__(self, other):
        other_trit = self._to_trit(other)
        if other_trit is None:
            return NotImplemented
        return self.value == other_trit.value

    __hash__ = Enum.__hash__

