class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        count = {}

        for el in strs:
            new_el = "".join(sorted(el))
            val = ()
            
            for char in new_el:
                val = val + (char,)

            if count.get(val):
                count[val].append(el)
            else:
                count[val] = [el]

        return list(count.values())
