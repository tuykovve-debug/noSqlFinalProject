sh.addShard("shard1ReplSet/shard1:27018")
sh.addShard("shard2ReplSet/shard2:27020")

sh.enableSharding("university")

sh.shardCollection("university.grades", { student_id: "hashed" })
sh.shardCollection("university.students", { student_id: "hashed" })