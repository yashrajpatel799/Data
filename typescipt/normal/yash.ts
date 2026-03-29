enum PatientStatus {
  Admitted = 0,
  Discharged = 1,
  UnderObservation = 2
}
let status1: PatientStatus = PatientStatus.Admitted;
console.log(status1)
type User = {
  name: string;
  age: number | null;
  email?: string;
};
 let user1: User = {
   name: "John Doe",
   age: null,
   email: "john@example.com"
};

let user2: User = {
   name: "Jane Doe",
   age: 25
};
function printUser(user: User): void {
  let ageInfo = user.age === null ? "Age not provided" : `Age: ${user.age}`;
  let emailInfo = user.email ? `Email: ${user.email}` : "Email not set";
  console.log(`${user.name} - ${ageInfo}, ${emailInfo}`);
}

printUser(user1); 
printUser(user2);

type Profile ={
 username : string,
 bio:null|string,
 avatar?:string
};

let user3:Profile ={
 username:"yash",
 bio:"cse"
};
function echoAny(arg: any): any { return arg; }
function echoGeneric<T>(arg: T): T { return arg; }

let x = echoAny(123);
let a = echoAny("123");
 // x: any (no type safety)
let y = echoGeneric(123);
let z = echoGeneric("123");


