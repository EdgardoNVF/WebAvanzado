import { Component, inject, OnInit, signal, WritableSignal } from '@angular/core';
import { Userform } from '../userform/userform';
import { Userservice } from '../../application/userservice';
import { User, UserCreate } from '../../domain/entities';
import { Usercard } from '../usercard/usercard';

@Component({
  imports: [Userform, Usercard],
  selector: 'app-body',
  styleUrl: './body.css',
  templateUrl: './body.html',
})
export class Body implements OnInit {
  private _service = inject(Userservice);

  error:WritableSignal<boolean>=signal(false);
  insert:WritableSignal<boolean> =signal(false);
  message:WritableSignal<string>=signal("");

  users:WritableSignal<User[]> = signal([]);

  ngOnInit(): void {
      this.getUsers();
  }

  getUsers(){
    this._service.getUsers().subscribe({
      next: values=>this.users.set(values),
      error: e => console.log(e)
    });
  }

  deleteUser(id:number){
    this._service.deleteUser(id).subscribe({
      next: ()=>this.users
                    .set(this.users().filter(t=>t.id!=id)),
      error: e=>console.log(e)
    });

  }
  
  insertUser(user:UserCreate){
    this._service.insertUser(user).subscribe({
      next: data => {
        this.users.update(actuales=>[...actuales,data]);
        this.insert.set(true);
        this.message.set("usuario insertado en backend");
        this.error.set(false);
      },
      error: e=>{
        this.error.set(true);
        this.message.set("error al insertar");
        this.insert.set(false);
      }
    });

  }


}
