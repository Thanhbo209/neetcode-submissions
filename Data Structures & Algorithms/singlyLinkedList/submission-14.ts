class Node {
    val: number;
    next: Node | null;
    constructor(val: number, next: Node | null) {
        this.val = val;
        this.next = next;
    }
}

class LinkedList {
    head: Node | null;
    tail: Node | null;
    constructor() {
        this.head = null;
        this.tail = null;
    }

    get(index: number): number {
        let curr = this.head;
        let i = 0;

        while (curr != null) {
            if (index == i) {
                return curr.val;
            }
            curr = curr.next;
            i++;
        }

        return -1;
    }

    insertHead(val: number): void {
        let newNode: Node = new Node(val, null); 
        newNode.next = this.head;
        this.head = newNode;

        if (this.tail == null) {
            this.tail = newNode;
        }
    }

    insertTail(val: number): void {
        let newNode: Node = new Node(val, null);

        if (this.tail == null) {
            this.insertHead(val)
        } else {
            this.tail.next = newNode;
            this.tail = newNode;
        }
    }

    remove(index: number): boolean {
        if (this.head == null) {
            return false
        }

        if (index == 0) {
            this.head = this.head.next;
            if (this.head == null) {
                this.tail = null;
            }
            return true;
        }

        let i = 0;
        let prev = null;
        let curr = this.head;

        while (curr != null) {
            if (index == i) {
                prev.next = curr.next;
                if (prev.next == null) {
                    this.tail = prev
                }
                return true;
            }
            prev = curr;
            curr = curr.next;
            i++;
        }
        return false;
    }

    /**
     * @return {number[]}
     */
    getValues(): number[] {
        const result: number[] = []; 
        let curr = this.head;

        while (curr != null) {
            result.push(curr.val);
            curr = curr.next;
        }

        return result;
    }
}
