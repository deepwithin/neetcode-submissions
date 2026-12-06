class Solution:

    def encode(self, strs: List[str]) -> str:
        if strs == []:
            return "<emptylist>"
        elif strs == [""]:
            return "<emptystr>"

        out = "#%".join(strs)

        return out


    def decode(self, s: str) -> List[str]:
        if s == "<emptylist>":
            return []
        elif s == "<emptystr>":
            return [""]

        return s.split("#%")






