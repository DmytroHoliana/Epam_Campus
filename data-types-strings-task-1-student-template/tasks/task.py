def get_fractions(a_b: str, c_b: str) -> str:
    a_num, a_den = map(int, a_b.split("/"))
    c_num, c_den = map(int, c_b.split("/"))
   
    result_num = a_num + c_num
    result_den = a_den  
    return f"{a_b} + {c_b} = {result_num}/{result_den}"