// 主JavaScript文件
document.addEventListener('DOMContentLoaded', function() {
    // 表单验证
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function(event) {
            let valid = true;
            const requiredInputs = form.querySelectorAll('[required]');

            requiredInputs.forEach(input => {
                if (!input.value.trim()) {
                    valid = false;
                    input.classList.add('error');
                } else {
                    input.classList.remove('error');
                }
            });

            if (!valid) {
                event.preventDefault();
                alert('请填写所有必填字段');
            }
        });
    });

    // 自动隐藏消息提示
    const messages = document.querySelectorAll('.alert');
    messages.forEach(message => {
        setTimeout(() => {
            message.style.opacity = '0';
            setTimeout(() => message.remove(), 300);
        }, 5000);
    });

    // 数字输入格式化
    const numberInputs = document.querySelectorAll('input[type="number"]');
    numberInputs.forEach(input => {
        input.addEventListener('blur', function() {
            if (this.value !== '') {
                // 保留两位小数
                const value = parseFloat(this.value);
                if (!isNaN(value)) {
                    this.value = value.toFixed(2);
                }
            }
        });
    });

    // 价格输入验证（售价不能低于进价）
    const purchasePriceInputs = document.querySelectorAll('input[name="purchase_price"], input[name="purchase_price"]');
    const salePriceInputs = document.querySelectorAll('input[name="sale_price"], input[name="sale_price"]');

    purchasePriceInputs.forEach(input => {
        input.addEventListener('blur', validatePrice);
    });

    salePriceInputs.forEach(input => {
        input.addEventListener('blur', validatePrice);
    });

    function validatePrice() {
        const form = this.closest('form');
        if (!form) return;

        const purchasePriceInput = form.querySelector('input[name="purchase_price"]');
        const salePriceInput = form.querySelector('input[name="sale_price"]');

        if (!purchasePriceInput || !salePriceInput) return;

        const purchasePrice = parseFloat(purchasePriceInput.value);
        const salePrice = parseFloat(salePriceInput.value);

        if (!isNaN(purchasePrice) && !isNaN(salePrice)) {
            if (salePrice < purchasePrice) {
                salePriceInput.classList.add('error');
                // 可以添加错误提示
            } else {
                salePriceInput.classList.remove('error');
            }
        }
    }

    // 库存预警颜色
    const stockBadges = document.querySelectorAll('.stock-badge');
    stockBadges.forEach(badge => {
        const stock = parseInt(badge.textContent);
        if (!isNaN(stock)) {
            if (stock < 10) {
                badge.classList.add('low-stock');
            }
        }
    });
});