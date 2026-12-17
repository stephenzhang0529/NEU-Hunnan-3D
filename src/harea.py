"""Remove the five-storey place holders, retaining the radiator groups for re-siting."""
replace('信息学馆错误的两院外墙和旧连接体',lambda o:o.name.startswith(('信息学馆 · 围合庭院','信息西院 · 斜交泛水','信息东院 · 斜交泛水'))or o.name in ('连廊','学馆 · 三角折面顶棚及风道'))
region(126.78,253.136,219.881,349.83)
region(131.27,199.93,213.409,220.316)
