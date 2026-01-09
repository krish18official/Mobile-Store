    function increment() {
        let q = document.getElementById("qty-cart");
        q.value = parseInt(q.value) + 1;
    }

    function decrement() {
        let q = document.getElementById("qty-cart");
        if (q.value > 1) {
            q.value = parseInt(q.value) - 1;
        }
    }