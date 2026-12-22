class LinkedList {
    private static class Node {
        Node next;
        int val;

        Node(int val) {
            this.val = val;
            this.next = null;
        }
    }

    private Node head;
    private Node tail;

    public LinkedList() {
        this.head = null;
        this.tail = null;
    }

    public int get(int index) {
        Node curr = this.head;
        int i = 0;
        while (curr != null) {
            if (index == i) {
                return curr.val;
            }

            curr = curr.next;
            i++;
        }

        return -1;
    }

    public void insertHead(int val) {
        Node newNode = new Node(val);
        newNode.next = this.head;
        this.head = newNode;

        if (this.tail == null) {
            this.tail = newNode;
        }
    }

    public void insertTail(int val) {
        Node newNode = new Node(val);
        if (this.head == null) {
            this.head = newNode;
            this.tail = newNode;
        } else {
            this.tail.next = newNode;
            this.tail = newNode;
        }
    }

    public boolean remove(int index) {
        if (index < 0 || this.head == null) {
            return false;
        }
        if (index == 0) {
            this.head = this.head.next;
            
            if (this.head == null) {
                this.tail = null;
            }

            return true;
        }

        Node prev = null;
        Node curr = this.head;
        int i = 0;
        while (curr != null) {
            if (index == i) {
                prev.next = curr.next;

                if (curr.next == null) {
                    this.tail = prev;
                }
                return true;
            }
            
            prev = curr;
            curr = curr.next;
            i++;
        }

        return false;
    }

    public ArrayList<Integer> getValues() {
        ArrayList<Integer> result = new ArrayList<>();
        Node curr = this.head;

        while (curr != null) {
            result.add(curr.val);
            curr = curr.next;
        } 

        return result;
    }
}
