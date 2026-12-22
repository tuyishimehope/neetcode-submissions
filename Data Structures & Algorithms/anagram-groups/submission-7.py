class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # groups = {}

        # for el in strs:
        #     key = "".join(sorted(el))

        #     if key in groups:
        #         groups[key].append(el)
        #     else:
        #         groups[key] = [el]

        # return list(groups.values())

        groups = {}

        for el in strs:
            key = [0] * 26

            for char in el:
                val = ord(char.lower()) - ord("a")
                key[val] += 1

            new_key = tuple(key)
            if new_key in groups:
                groups[new_key].append(el)
            else:
                groups[new_key] = [el]

        return list(groups.values())

