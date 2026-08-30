results = [
    {"name": "test1", "status": "PASSED"},
    {"name": "test2", "status": "FAILED"},
    {"name": "test3", "status": "PASSED"},
    {"name": "test4", "status": "FAILED"},
    {"name": "test5", "status": "PASSED"},
]

def group_byStatus(results):
    count= {}

    for value in results: 
      print (value)
      status = value["status"]
      count[status] =  count.get(status , 0) + 1

    return count


print(group_byStatus(results))
    