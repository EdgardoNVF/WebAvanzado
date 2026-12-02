export interface UserCreate{
    name:string;
    email:string;
    surname:string;
    address:string;
}

export interface User extends UserCreate{
    id:number;
}