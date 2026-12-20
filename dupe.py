student_data={"id1":{"name":"Sara","Class":"V","subject_intregation":"English,Math,Science"},
              "id2":{"name":"David","Class":"V","subject_intregation":"English,Math,Science"},
              "id3":{"name":"Sara","Class":"V","subject_intregation":"English,Math,Science"},
              "id4":{"name":"Surya","Class":"V","subject_intregation":"English,Math,Science"},}
result={}
seen_keys=[]
for x,y in student_data.items():
    unique_key = (y["name"],y["Class"],y["subject_intregation"])
    if unique_key not in seen_keys:
        seen_keys.append(unique_key)
        result[x]=y
for k,v in result.items():
    print(k,":",v)