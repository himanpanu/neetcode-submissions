class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return 'EMPTY'
        return '#'.join(''.join(f"{ord(c):06d}" for c in st) for st in strs)

    def decode(self, s: str) -> List[str]:
        if s=="EMPTY":
            return []
        return [
            "".join(chr(int(st[i:i+6])) for i in range(0, len(st), 6))
            for st in s.split('#')
        ]

