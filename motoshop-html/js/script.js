document.addEventListener("DOMContentLoaded", () => {
    let cartCount = 0;

    // Lấy tất cả các phần tử hình ảnh trong slider
    const slides = document.querySelectorAll('.slider .slide');
    let slideIndex = 0; 
    // Hiển thị slide đầu tiên
    function showSlide(index) {
        // Ẩn tất cả các ảnh
        slides.forEach((slide, i) => {
            slide.style.display = 'none';
        });
        // Hiển thị ảnh tại index
        slides[index].style.display = 'block';
    }

    // Hiển thị ảnh đầu tiên khi tải trang
    showSlide(slideIndex);

    // Xử lý sự kiện khi nhấn nút < (prev)
    document.querySelector('.prev').addEventListener('click', () => {
        slideIndex = (slideIndex === 0) ? slides.length - 1 : slideIndex - 1;
        showSlide(slideIndex);
    });

    // Xử lý sự kiện khi nhấn nút > (next)
    document.querySelector('.next').addEventListener('click', () => {
        slideIndex = (slideIndex === slides.length - 1) ? 0 : slideIndex + 1;
        showSlide(slideIndex);

        console.log("Banner loaded!");
    });

    // Tự động chuyển slide sau mỗi 5 giây
    setInterval(() => {
        slideIndex = (slideIndex === slides.length - 1) ? 0 : slideIndex + 1;
        showSlide(slideIndex);
    }, 5000);

    // ------ CẬP NHẬT DANH SÁCH SẢN PHẨM XE MÁY ------
    const productData = [
        { img: "images/winnerx-thethao.jpg", name: "WINNER X 2024", category: "xe-con", price: 46160000, link: "../xecontay/winnerx.html" },
        { img: "images/cb350.png", name: "CB350 H'ness", category: "xe-con", price: 129990000, link: "../xecontay/cb350.html" },
        { img: "images/cb500.png", name: "CB500 Hornet", category: "xe-con", price: 184990000, link: "../xecontay/cb500.html" },
        { img: "images/cb650r.png", name: "CB650R 2024", category: "xe-con", price: 256990000, link: "../xecontay/cb650r.html" },
        { img: "images/cb1000.png", name: "CB1000 Hornet", category: "xe-con", price: 339900000, link: "../xecontay/cb1000.html" },
        { img: "images/cb1000r.jpg", name: "CB1000R 2023", category: "xe-con", price: 510500000, link: "../xecontay/cb1000r.html" },
        { img: "images/cbr150r.png", name: "CBR150R", category: "xe-con", price: 72290000, link: "../xecontay/cbr150r.html" },
        { img: "images/cbr500r.png", name: "CBR500R 2024", category: "xe-con", price: 192990000, link: "../xecontay/cbr500r.html" },
        { img: "images/cbr650r.png", name: "CBR650R 2024", category: "xe-con", price: 264990000, link: "../xecontay/cbr650r.html" },
        { img: "images/cbr1000rr-r.png", name: "CBR1000RR-R Fireblade SP 2024", category: "xe-con", price: 1051000000, link: "../xecontay/cbr1000rr.html" },
        { img: "images/rebel500.png", name: "REBEL 500 2025", category: "xe-con", price: 181300000, link: "../xecontay/rebel500.html" },
        { img: "images/rebel1100.png", name: "REBEL 1100 2023", category: "xe-con", price: 449500000, link: "../xecontay/rebel1100.html" },
        { img: "images/goldwing2024.png", name: "Gold Wing 2024", category: "xe-con", price: 1231500000, link: "../xecontay/goldwing.html" },
        { img: "images/SH350i.webp", name: "SH350i", category: "xe-ga", price: 151190000, link: "../xetayga/sh350i.html" },
        { img: "images/sh160i.png", name: "SH160i/125i", category: "xe-ga", price: 73921091, link: "../xetayga/sh160i.html" },
        { img: "images/shmode125.png", name: "SH Mode 125", category: "xe-ga", price: 57132000, link: "../xetayga/shmode.html" },
        { img: "images/vario160.png", name: "VARIO 160", category: "xe-ga", price: 51990000, link: "../xetayga/vario160.html" },
        { img: "images/airblade160-125.png", name: "Air Blade 160/125", category: "xe-ga", price: 42012000, link: "../xetayga/ab160.html" },
        { img: "images/vario125.png", name: "VARIO 125", category: "xe-ga", price: 40735637, link: "../xetayga/vario125.html" },
        { img: "images/leadabs.png", name: "LEAD ABS", category: "xe-ga", price: 39557455, link: "../xetayga/lead.html" },
        { img: "images/vision.png", name: "VISION", category: "xe-ga", price: 31310182, link: "../xetayga/vision.html" },
        { img: "images/superclubc125.png", name: "Super Cub C125", category: "xe-so", price: 86292000, link: "../xeso/cub.html" },
        { img: "images/future125fi.png", name: "Future 125 FI", category: "xe-so", price: 30524727, link: "../xeso/future.html" },
        { img: "images/wavealphacd.png", name: "Wave Alpha phiên bản cổ điển", category: "xe-so", price: 18939273, link: "../xeso/wavealpha.html" },
        { img: "images/waversx.png", name: "Wave RSX", category: "xe-so", price: 22032000, link: "../xeso/waversx.html" },
        { img: "images/blade.png", name: "Blade", category: "xe-so", price: 18900000, link: "../xeso/blade.html" },
        { img: "images/wavealpha110.png", name: "Wave Alpha 110", category: "xe-so", price: 17859273, link: "../xeso/wave110.html" },
    ];

    const productContainer = document.getElementById("product-container");
    const loadMoreBtn = document.getElementById("load-more-btn");
    const filterButtons = document.querySelectorAll(".filter-btn");

    if (!productContainer) {
        console.error("Không tìm thấy product-container!");
        return;
    }

    let currentProductIndex = 0;
    const itemsPerLoad = 8; 
    let currentCategory = "all";

    function renderProducts(filter = "all") {
        productContainer.innerHTML = ""; 
        let filteredProducts = productData.filter(product => filter === "all" || product.category === filter);
        currentProductIndex = 0;

        for (let i = 0; i < itemsPerLoad && i < filteredProducts.length; i++) {
            let productDiv = document.createElement("div");
            productDiv.classList.add("product", "show");
            productDiv.innerHTML = `
            <a href="${filteredProducts[i].link}" class="product-link">
                <img src="${filteredProducts[i].img}" alt="${filteredProducts[i].name}">
                <p>${filteredProducts[i].name}</p>
                <p class="price">Giá từ: <span class="money">${filteredProducts[i].price.toLocaleString()} VNĐ</span></p>
            </a>
        `;
            productContainer.appendChild(productDiv);
        }

        currentProductIndex += itemsPerLoad;
        loadMoreBtn.style.display = currentProductIndex >= filteredProducts.length ? "none" : "block";
    }

    // Xử lý nút lọc
    filterButtons.forEach(button => {
        button.addEventListener("click", (event) => {
            currentCategory = event.target.dataset.category;
            renderProducts(currentCategory);
        });
    });

    // Xử lý "Xem thêm"
    loadMoreBtn.addEventListener("click", () => {
        let filteredProducts = productData.filter(product => currentCategory === "all" || product.category === currentCategory);
        for (let i = currentProductIndex; i < currentProductIndex + itemsPerLoad && i < filteredProducts.length; i++) {
            let productDiv = document.createElement("div");
            productDiv.classList.add("product", "show");
            productDiv.innerHTML = `
                <img src="${filteredProducts[i].img}" alt="${filteredProducts[i].name}">
                <p>${filteredProducts[i].name}</p>
                <p class="price">Giá từ: <span class="money">${filteredProducts[i].price.toLocaleString()} VNĐ</span></p>
            `;
            productContainer.appendChild(productDiv);
        }

        currentProductIndex += itemsPerLoad;
        if (currentProductIndex >= filteredProducts.length) {
            loadMoreBtn.style.display = "none";
        }
    });

    // Lấy tham số category từ URL
    const urlParams = new URLSearchParams(window.location.search);
    const defaultCategory = urlParams.get('category') || "all";

    // Gán giá trị mặc định
    currentCategory = defaultCategory;

    // Render sản phẩm theo category mặc định
    renderProducts(defaultCategory);

    // Tô đậm nút lọc tương ứng 
    filterButtons.forEach(button => {
        if (button.dataset.category === defaultCategory) {
            button.classList.add("active"); // giả sử có class .active để highlight
        } else {
            button.classList.remove("active");
        }
    });

    // ------ CẬP NHẬT DANH SÁCH SẢN PHẨM PHỤ KIỆN, PHỤ TÙNG, DẦU NHỚT ------
    
    const accessoryData = {
        brakes: [
            { img: "images/muhiway.png", name: "Mũ Hilway Tiêu Chuẩn", price: "136.473 VNĐ" },
            { img: "images/mujetcd.png", name: "Mũ Jet Cổ Điển", price: "411.382 VNĐ" },
            { img: "images/mujetthoitrang.png", name: "Mũ Jet Thời Trang", price: "313.200" },
            { img: "images/munex30.jpg", name: "Mũ cả đầu không cằm Nex 30", price: "669.000 VNĐ" },
            { img: "images/munex70.jpg", name: "Mũ cả đầu Nex 70", price: "1.099.000 VNĐ" }
        ],
        tires: [
            { img: "images/loptruoc.jpg", name: "Lốp trước", price: "191.000 VNĐ" },
            { img: "images/lopsau.png", name: "Lốp sau", price: "228.000 VNĐ" },
            { img: "images/acquy.png", name: "Ắc Quy", price: "239.000 VNĐ" },
            { img: "images/bomaphanhdau.jpg", name: "Bộ Nhông Xích", price: "175.000 VNĐ" },
            { img: "images/bonhongxich.png", name: "Bộ Má Phanh Đầu", price: "113.000 VNĐ" }
        ],
        engine: [
            { img: "images/dauhopso.jpg", name: "Dầu hộp số", price: "36.000 VNĐ" },
            { img: "images/daugiamxoc.jpg", name: "Dầu giảm xóc", price: "35.000 VNĐ" },
            { img: "images/dungdichvesinhkimphun.jpg", name: "Dung dịch vệ sinh kim phun và buồng đốt xe máy", price: "52.000 VNĐ" },
            { img: "images/nuoclammat.png", name: "Nước làm mát", price: "38.000 VNĐ" },
            { img: "images/daulamsachboitronxich.png", name: "Dầu làm sạch và bôi trơn xích (sên) tải Honda", price: "199.000 VNĐ" }
        ]
    };

    const accessoryButtons = document.querySelectorAll(".accessory-btn");
    const accessoryList = document.getElementById("accessory-list");

    accessoryButtons.forEach(button => {
        button.addEventListener("click", function () {
            const type = this.dataset.type;
            const items = accessoryData[type];

            // Xóa danh sách cũ
            accessoryList.innerHTML = "";

            // Thêm sản phẩm mới
            items.forEach(item => {
                const div = document.createElement("div");
                div.classList.add("accessory-item");
                div.innerHTML = `
                    <img src="${item.img}" alt="${item.name}">
                    <p>${item.name}</p>
                    <p class="price">${item.price}</p>
                `;
                accessoryList.appendChild(div);
            });
        });
    });
    const helmetButton = document.querySelector(".accessory-btn[data-type='brakes']");
    if (helmetButton) {
        helmetButton.click();
    }

    const footerToggle = document.getElementById('footerToggle');
    const footerExpanded = document.getElementById('footerExpanded');
    const arrowIcon = document.querySelector('.arrow-icon');

    footerToggle.addEventListener('click', () => {
    footerExpanded.classList.toggle('show');
    arrowIcon.textContent = footerExpanded.classList.contains('show') ? '﹀' : '︿';
  });

  document.getElementById("scrollToTopBtn").addEventListener("click", function () {
    window.scrollTo({
      top: 0,
      behavior: "smooth"
    });
  });
  const updateCartCount = () => {
    const cartItems = JSON.parse(localStorage.getItem('cart')) || [];
    const totalQuantity = cartItems.reduce((sum, item) => sum + item.quantity, 0);
    const countElement = document.getElementById('cart-count');

    if (countElement) {
        if (totalQuantity > 0) {
            countElement.textContent = totalQuantity;
            countElement.style.display = 'inline-block';
        } else {
            countElement.style.display = 'none';
        }
    }
};

updateCartCount();
});