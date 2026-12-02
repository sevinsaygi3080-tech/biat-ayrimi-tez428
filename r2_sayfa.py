# -*- coding: utf-8 -*-
"""vol7_djvu.xml: OBJECT sirasi <-> tarama numarasi (PARAM PAGE) haritasi.
Amac: OBJECT #k hangi _0NNN taramasina karsilik, kaymalar nerede."""
import re

s = open("/home/user/degoje_txt/vol7_djvu.xml", encoding="utf-8").read()
pages = re.findall(r'name="PAGE" value="[^"]*_([0-9]{4})\.djvu"', s)
nums = [int(x) for x in pages]
print("n OBJECT =", len(nums))
print("first10:", nums[:10])
print("last5:", nums[-5:])

print("\nidx360-370:", [(i + 1, nums[i]) for i in range(359, 370)])
print("\nidx576-596:", [(i + 1, nums[i]) for i in range(575, 596)])

mono = all(nums[i] < nums[i + 1] for i in range(len(nums) - 1))
print("\nmonotonik artan:", mono)
skips = [(i + 1, nums[i], nums[i + 1]) for i in range(len(nums) - 1) if nums[i + 1] != nums[i] + 1]
print("atlayislar (OBJECT#, once, sonra):", skips)
