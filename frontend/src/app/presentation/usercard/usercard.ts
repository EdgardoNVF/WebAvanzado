import { Component, input, output } from '@angular/core';
import { User } from '../../domain/entities';

@Component({
  imports: [],
  selector: 'app-usercard',
  styleUrl: './usercard.css',
  templateUrl: './usercard.html',
})
export class Usercard {
 
  //usuario obligatorio
  userInput = input.required<User>();

  idUser = output<number>();

  emitUserId(){
    this.idUser.emit(this.userInput().id);
  }


}
