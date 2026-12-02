import { HttpClient } from '@angular/common/http';
import { inject, Service } from '@angular/core';
import { Observable, timeout } from 'rxjs';
import { User, UserCreate } from '../domain/entities';

@Service()
export class Userservice {
    private _http=inject(HttpClient);
    private _apiURI="http://localhost:8000/api/users";

    getUsers():Observable<User[]>{
        return this._http.get<User[]>(this._apiURI).pipe(timeout(3000));
    }

    insertUser(user:UserCreate):Observable<User>{
        return this._http.post<User>(this._apiURI,user).pipe(timeout(3000));
      
    }

    deleteUser(id:number):Observable<void>{
        return this._http.delete<void>(`${this._apiURI}/${id}`).pipe(timeout(3000));
    }
}
