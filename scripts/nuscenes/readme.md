# nuscenes mini dataset analysis findings

---

* The most important here is to understand the nuscenes_object.get() method. For this we need to pass the table name first and the particular token for
that table; otherwise it will be an keyerror. For example, sample table does have scene token but we can not use this token to retrive sample table
information. Rather we have to use sample token to do so.

* The best way to play with this dataset is by following the nuscenes-devkit repo and reading their tutorials, codes, and guideline.

* For self-exploration and understanding, I believe the most helpful figure is schema. This shows the connection between the tables and how to refer them.

* I have developed separate scripts here for understanding purpose. The experimental folder is mostly based on devkit functions or pieces of codes something like that.

* Before organizing the scripts here, I played and experimented things from experimental folder and that one is bit messy than this one.

* The nuscenes class scripts hold everything we need to know and explore.


---
