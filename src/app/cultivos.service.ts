import { inject, Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';

export interface Huerto {
  id: number;
  nombre: string;
}

export interface Cultivo {
  id: number;
  nombre: string;
  tipo: string;
  estado: 'sembrado' | 'creciendo' | 'cosechado';
  fecha_siembra: string;
  huerto: number;
  huerto_detalle: Huerto;
}

@Injectable({ providedIn: 'root' })
export class CultivosService {
  private readonly http = inject(HttpClient);

  listar() {
    return this.http.get<Cultivo[]>('http://127.0.0.1:8001/api/cultivos/');
  }
}

