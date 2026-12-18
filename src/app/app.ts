import { Component, DestroyRef, inject, OnInit, signal } from '@angular/core';
import { takeUntilDestroyed } from '@angular/core/rxjs-interop';
import { finalize } from 'rxjs';
import { Cultivo, CultivosService } from './cultivos.service';

@Component({
  selector: 'app-root',
  templateUrl: './app.html',
  styleUrl: './app.css',
})
export class App implements OnInit {
  private readonly servicio = inject(CultivosService);
  private readonly destroyRef = inject(DestroyRef);
  protected readonly cultivos = signal<Cultivo[]>([]);
  protected readonly cargando = signal(true);
  protected readonly error = signal(false);

  ngOnInit() {
    this.cargar();
  }

  protected cargar() {
    this.cargando.set(true);
    this.error.set(false);
    this.servicio.listar().pipe(
      takeUntilDestroyed(this.destroyRef),
      finalize(() => this.cargando.set(false)),
    ).subscribe({
      next: (registros) => this.cultivos.set(registros),
      error: () => this.error.set(true),
    });
  }
}

