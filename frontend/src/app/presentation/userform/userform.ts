import { Component, output, signal, WritableSignal } from '@angular/core';
import { UserCreate } from '../../domain/entities';
import { FormsModule } from '@angular/forms';

@Component({
  imports: [FormsModule],
  selector: 'app-userform',
  styleUrl: './userform.css',
  templateUrl: './userform.html',
})
export class Userform {
  user:WritableSignal<UserCreate> = signal({
    name:"",
    email:"",
    surname:"",
    address:""
  });

  userNew = output<UserCreate>();

  error:WritableSignal<boolean> = signal(false);
  message:WritableSignal<string> =signal("");

  emitUser(){
    const regex=/^[a-zA-Z]{3,100}$/

    if(regex.test(this.user().name)){
       this.userNew.emit(this.user());
       this.error.set(false);
       this.message.set("");
    }else{
      this.error.set(true);
      this.message.set("No se permite números..");
    }


  }


}
