class TrieNode:
    def __init__(self): 
        self.children = {}
        self.is_word = False
class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        cur = self.root
        for c in word: 
            if c not in cur.children: 
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.is_word = True


    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_word

    def startsWith(self, prefix: str) -> bool:
        return self._walk(prefix) is not None
    
    def _walk(self, s:str):
        cur = self.root
        for c in s: 
            if c not in cur.children:
                return None 
            cur = cur.children[c]
        return cur
        
        