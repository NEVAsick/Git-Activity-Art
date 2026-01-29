# 🎨 Git Activity Art

Небольшой GUI-инструмент, позволяющий рисовать пиксель-арт 
прямо на графике активности GitHub путём создания 
коммитов с нужными датами.


## ✨ Возможности

- **Визуальный редактор** — копия сетки GitHub 
- **5 уровней активности** — от 0 до 4 коммитов в день 
- **Выбор года** — от 2008 до 2050
- **Однокнопочная генерация** — создание всех коммитов одним кликом


## 📸 Примеры

<div align="center">

### График в приложении
<img src="assets/helloApp.png" width="auto" alt="helloApp">

### Результат на GitHub
<img src="assets/helloGit.png" width="auto" alt="helloGit">

</div>


## 🚀 Старт

### 1️⃣ Клонируйте этот репозиторий
```bash
git clone https://github.com/NEVAsick/Git-Activity-Art.git
cd Git-Activity-Art
```

### 2️⃣ Установите единственную зависимость
```bash
pip install gitpython
```

### 3️⃣ Создайте и клонируйте ваш *целевой* репозиторий для рисунка
##### **Замените ссылку на свою!**
```bash
git clone https://github.com/yourname/your-art-repo.git git-art
```

### 4️⃣ Запустите и рисуйте
```bash
python gui.py
```
