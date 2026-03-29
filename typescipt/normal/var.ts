type user ={
    name: string,
    email?:string
};
let us : user = {
     name:"yash"
};
 interface pa {name: string};
 interface pb{ age: number};
 type pc = pa & pb; 