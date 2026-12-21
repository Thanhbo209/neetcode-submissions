class DynamicArray {
    private arr: number[];
    private size: number;
    private capacity: number;
    constructor(capacity: number) {
        this.capacity = capacity;
        this.size = 0;
        this.arr = new Array<number>(capacity).fill(0);
    }
        
    get(i: number): number {
        return this.arr[i];
    }

    set(i: number, n: number): void {
        this.arr[i] = n;
    }

    pushback(n: number): void {
        if (this.size === this.capacity) {
            this.resize();
        }
        this.arr[this.size] = n;
        this.size++;
    }

    popback(): number {
        this.size--;
        return this.arr[this.size];
    }

    resize(): void {
        this.capacity *= 2;
        const newArr = new Array<number>(this.capacity).fill(0);

        for (let i = 0; i < this.size; i++) {
            newArr[i] = this.arr[i];
        }

        this.arr = newArr;
    }

    getSize(): number {
        return this.size;
    }

    getCapacity(): number {
        return this.capacity;
    }
}
