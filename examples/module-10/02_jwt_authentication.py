"""
JWT令牌认证示例
演示如何生成JWT令牌、验证令牌和提取用户信息

JWT (JSON Web Token) 是一种开放标准，用于在各方之间安全地传输信息。
JWT由三部分组成：Header、Payload、Signature

安装依赖：
pip install pyjwt bcrypt python-multipart

运行方式：
python 02_jwt_authentication.py
"""

import jwt
import bcrypt
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
import json

class JWTManager:
    """JWT令牌管理器"""
    
    def __init__(self, secret_key: str, algorithm: str = "HS256"):
        """
        初始化JWT管理器
        
        Args:
            secret_key: 用于签名的密钥
            algorithm: 签名算法
        """
        self.secret_key = secret_key
        self.algorithm = algorithm
        self.access_token_expire_minutes = 30
        self.refresh_token_expire_days = 7
    
    def create_access_token(self, data: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
        """
        创建访问令牌
        
        Args:
            data: 要编码的数据
            expires_delta: 过期时间增量
            
        Returns:
            JWT访问令牌
        """
        to_encode = data.copy()
        
        if expires_delta:
            expire = datetime.utcnow() + expires_delta
        else:
            expire = datetime.utcnow() + timedelta(minutes=self.access_token_expire_minutes)
        
        to_encode.update({
            "exp": expire,
            "iat": datetime.utcnow(),
            "type": "access"
        })
        
        encoded_jwt = jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)
        return encoded_jwt
    
    def create_refresh_token(self, data: Dict[str, Any]) -> str:
        """
        创建刷新令牌
        
        Args:
            data: 要编码的数据
            
        Returns:
            JWT刷新令牌
        """
        to_encode = data.copy()
        expire = datetime.utcnow() + timedelta(days=self.refresh_token_expire_days)
        
        to_encode.update({
            "exp": expire,
            "iat": datetime.utcnow(),
            "type": "refresh"
        })
        
        encoded_jwt = jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)
        return encoded_jwt
    
    def verify_token(self, token: str) -> Optional[Dict[str, Any]]:
        """
        验证令牌
        
        Args:
            token: JWT令牌
            
        Returns:
            解码后的数据，如果验证失败返回None
        """
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
            return payload
        except jwt.ExpiredSignatureError:
            print("令牌已过期")
            return None
        except jwt.InvalidTokenError:
            print("无效的令牌")
            return None
    
    def get_token_type(self, token: str) -> Optional[str]:
        """获取令牌类型"""
        payload = self.verify_token(token)
        if payload:
            return payload.get("type")
        return None
    
    def is_token_expired(self, token: str) -> bool:
        """检查令牌是否过期"""
        try:
            jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
            return False
        except jwt.ExpiredSignatureError:
            return True
        except jwt.InvalidTokenError:
            return True

class PasswordManager:
    """密码管理器"""
    
    @staticmethod
    def hash_password(password: str) -> str:
        """
        哈希密码
        
        Args:
            password: 明文密码
            
        Returns:
            哈希后的密码
        """
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
        return hashed.decode('utf-8')
    
    @staticmethod
    def verify_password(password: str, hashed_password: str) -> bool:
        """
        验证密码
        
        Args:
            password: 明文密码
            hashed_password: 哈希后的密码
            
        Returns:
            密码是否匹配
        """
        return bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8'))

class User:
    """用户类"""
    
    def __init__(self, user_id: int, username: str, email: str, password_hash: str, 
                 roles: list = None, is_active: bool = True):
        self.id = user_id
        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.roles = roles or ["user"]
        self.is_active = is_active
        self.created_at = datetime.utcnow()
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "roles": self.roles,
            "is_active": self.is_active,
            "created_at": self.created_at.isoformat()
        }
    
    def has_role(self, role: str) -> bool:
        """检查用户是否有指定角色"""
        return role in self.roles
    
    def has_permission(self, permission: str) -> bool:
        """检查用户是否有指定权限"""
        # 简化的权限检查逻辑
        role_permissions = {
            "admin": ["read", "write", "delete", "manage_users"],
            "moderator": ["read", "write", "delete"],
            "user": ["read", "write"],
            "guest": ["read"]
        }
        
        for role in self.roles:
            if permission in role_permissions.get(role, []):
                return True
        return False

class AuthenticationService:
    """认证服务"""
    
    def __init__(self, secret_key: str):
        self.jwt_manager = JWTManager(secret_key)
        self.password_manager = PasswordManager()
        self.users_db = {}  # 模拟用户数据库
        self.blacklisted_tokens = set()  # 黑名单令牌
        self.user_counter = 0
    
    def register_user(self, username: str, email: str, password: str, roles: list = None) -> User:
        """
        注册用户
        
        Args:
            username: 用户名
            email: 邮箱
            password: 密码
            roles: 角色列表
            
        Returns:
            创建的用户对象
        """
        # 检查用户名和邮箱是否已存在
        for user in self.users_db.values():
            if user.username == username:
                raise ValueError("用户名已存在")
            if user.email == email:
                raise ValueError("邮箱已存在")
        
        self.user_counter += 1
        password_hash = self.password_manager.hash_password(password)
        
        user = User(
            user_id=self.user_counter,
            username=username,
            email=email,
            password_hash=password_hash,
            roles=roles or ["user"]
        )
        
        self.users_db[self.user_counter] = user
        print(f"用户注册成功: {username}")
        return user
    
    def authenticate_user(self, username: str, password: str) -> Optional[User]:
        """
        认证用户
        
        Args:
            username: 用户名
            password: 密码
            
        Returns:
            认证成功返回用户对象，失败返回None
        """
        # 查找用户
        user = None
        for u in self.users_db.values():
            if u.username == username:
                user = u
                break
        
        if not user:
            print("用户不存在")
            return None
        
        if not user.is_active:
            print("用户已被禁用")
            return None
        
        # 验证密码
        if not self.password_manager.verify_password(password, user.password_hash):
            print("密码错误")
            return None
        
        print(f"用户认证成功: {username}")
        return user
    
    def login(self, username: str, password: str) -> Optional[Dict[str, str]]:
        """
        用户登录
        
        Args:
            username: 用户名
            password: 密码
            
        Returns:
            登录成功返回令牌信息，失败返回None
        """
        user = self.authenticate_user(username, password)
        if not user:
            return None
        
        # 创建令牌数据
        token_data = {
            "sub": str(user.id),  # subject (用户ID)
            "username": user.username,
            "email": user.email,
            "roles": user.roles
        }
        
        # 生成令牌
        access_token = self.jwt_manager.create_access_token(token_data)
        refresh_token = self.jwt_manager.create_refresh_token({"sub": str(user.id)})
        
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer",
            "expires_in": self.jwt_manager.access_token_expire_minutes * 60
        }
    
    def refresh_access_token(self, refresh_token: str) -> Optional[Dict[str, str]]:
        """
        刷新访问令牌
        
        Args:
            refresh_token: 刷新令牌
            
        Returns:
            新的访问令牌信息
        """
        # 验证刷新令牌
        payload = self.jwt_manager.verify_token(refresh_token)
        if not payload or payload.get("type") != "refresh":
            print("无效的刷新令牌")
            return None
        
        # 检查令牌是否在黑名单中
        if refresh_token in self.blacklisted_tokens:
            print("刷新令牌已被撤销")
            return None
        
        # 获取用户信息
        user_id = int(payload.get("sub"))
        user = self.users_db.get(user_id)
        if not user or not user.is_active:
            print("用户不存在或已被禁用")
            return None
        
        # 创建新的访问令牌
        token_data = {
            "sub": str(user.id),
            "username": user.username,
            "email": user.email,
            "roles": user.roles
        }
        
        access_token = self.jwt_manager.create_access_token(token_data)
        
        return {
            "access_token": access_token,
            "token_type": "bearer",
            "expires_in": self.jwt_manager.access_token_expire_minutes * 60
        }
    
    def get_current_user(self, token: str) -> Optional[User]:
        """
        根据令牌获取当前用户
        
        Args:
            token: 访问令牌
            
        Returns:
            用户对象
        """
        # 验证令牌
        payload = self.jwt_manager.verify_token(token)
        if not payload or payload.get("type") != "access":
            return None
        
        # 检查令牌是否在黑名单中
        if token in self.blacklisted_tokens:
            return None
        
        # 获取用户
        user_id = int(payload.get("sub"))
        user = self.users_db.get(user_id)
        
        if not user or not user.is_active:
            return None
        
        return user
    
    def logout(self, token: str) -> bool:
        """
        用户登出（将令牌加入黑名单）
        
        Args:
            token: 访问令牌
            
        Returns:
            是否成功登出
        """
        payload = self.jwt_manager.verify_token(token)
        if payload:
            self.blacklisted_tokens.add(token)
            print("用户登出成功")
            return True
        return False
    
    def check_permission(self, token: str, required_permission: str) -> bool:
        """
        检查用户权限
        
        Args:
            token: 访问令牌
            required_permission: 所需权限
            
        Returns:
            是否有权限
        """
        user = self.get_current_user(token)
        if not user:
            return False
        
        return user.has_permission(required_permission)
    
    def get_user_info(self, token: str) -> Optional[Dict[str, Any]]:
        """
        获取用户信息
        
        Args:
            token: 访问令牌
            
        Returns:
            用户信息
        """
        user = self.get_current_user(token)
        if user:
            return user.to_dict()
        return None

def demonstrate_jwt_authentication():
    """演示JWT认证功能"""
    print("=== JWT认证演示 ===\n")
    
    # 创建认证服务
    auth_service = AuthenticationService("your-secret-key-here")
    
    print("1. 用户注册")
    try:
        # 注册用户
        user1 = auth_service.register_user("alice", "alice@example.com", "password123", ["user"])
        user2 = auth_service.register_user("bob", "bob@example.com", "password456", ["user", "moderator"])
        user3 = auth_service.register_user("admin", "admin@example.com", "admin123", ["admin"])
        
        print(f"注册用户: {user1.username}, {user2.username}, {user3.username}")
    except ValueError as e:
        print(f"注册失败: {e}")
    print()
    
    print("2. 用户登录")
    # 正确登录
    login_result = auth_service.login("alice", "password123")
    if login_result:
        access_token = login_result["access_token"]
        refresh_token = login_result["refresh_token"]
        print("登录成功!")
        print(f"访问令牌: {access_token[:50]}...")
        print(f"刷新令牌: {refresh_token[:50]}...")
        print(f"令牌类型: {login_result['token_type']}")
        print(f"过期时间: {login_result['expires_in']}秒")
    else:
        print("登录失败")
    print()
    
    # 错误登录
    print("3. 错误登录测试")
    wrong_login = auth_service.login("alice", "wrongpassword")
    if not wrong_login:
        print("密码错误，登录失败（符合预期）")
    print()
    
    print("4. 获取用户信息")
    if access_token:
        user_info = auth_service.get_user_info(access_token)
        if user_info:
            print("当前用户信息:")
            print(json.dumps(user_info, indent=2, ensure_ascii=False))
        else:
            print("获取用户信息失败")
    print()
    
    print("5. 权限检查")
    if access_token:
        permissions = ["read", "write", "delete", "manage_users"]
        for permission in permissions:
            has_permission = auth_service.check_permission(access_token, permission)
            print(f"权限 '{permission}': {'✓' if has_permission else '✗'}")
    print()
    
    print("6. 管理员权限测试")
    admin_login = auth_service.login("admin", "admin123")
    if admin_login:
        admin_token = admin_login["access_token"]
        print("管理员登录成功")
        
        permissions = ["read", "write", "delete", "manage_users"]
        for permission in permissions:
            has_permission = auth_service.check_permission(admin_token, permission)
            print(f"管理员权限 '{permission}': {'✓' if has_permission else '✗'}")
    print()
    
    print("7. 令牌刷新")
    if refresh_token:
        new_token_info = auth_service.refresh_access_token(refresh_token)
        if new_token_info:
            new_access_token = new_token_info["access_token"]
            print("令牌刷新成功!")
            print(f"新访问令牌: {new_access_token[:50]}...")
        else:
            print("令牌刷新失败")
    print()
    
    print("8. 用户登出")
    if access_token:
        logout_success = auth_service.logout(access_token)
        if logout_success:
            print("登出成功")
            
            # 尝试使用已登出的令牌
            user_info = auth_service.get_user_info(access_token)
            if not user_info:
                print("已登出的令牌无法获取用户信息（符合预期）")
    print()
    
    print("9. 令牌解析演示")
    # 创建一个新的令牌用于演示
    demo_login = auth_service.login("bob", "password456")
    if demo_login:
        demo_token = demo_login["access_token"]
        
        # 手动解析令牌（仅用于演示，实际应用中不建议这样做）
        jwt_manager = JWTManager("your-secret-key-here")
        payload = jwt_manager.verify_token(demo_token)
        
        if payload:
            print("令牌内容:")
            print(json.dumps(payload, indent=2, ensure_ascii=False, default=str))
        
        # 检查令牌是否过期
        is_expired = jwt_manager.is_token_expired(demo_token)
        print(f"令牌是否过期: {is_expired}")
    
    print("\n演示完成!")

def demonstrate_password_hashing():
    """演示密码哈希功能"""
    print("\n=== 密码哈希演示 ===")
    
    password_manager = PasswordManager()
    
    # 原始密码
    original_password = "mySecurePassword123"
    print(f"原始密码: {original_password}")
    
    # 哈希密码
    hashed_password = password_manager.hash_password(original_password)
    print(f"哈希后密码: {hashed_password}")
    
    # 验证密码
    is_valid = password_manager.verify_password(original_password, hashed_password)
    print(f"密码验证结果: {is_valid}")
    
    # 错误密码验证
    wrong_password = "wrongPassword"
    is_wrong_valid = password_manager.verify_password(wrong_password, hashed_password)
    print(f"错误密码验证结果: {is_wrong_valid}")
    
    # 演示每次哈希结果不同（因为使用了随机盐）
    print("\n多次哈希同一密码的结果:")
    for i in range(3):
        hash_result = password_manager.hash_password(original_password)
        print(f"第{i+1}次: {hash_result}")

if __name__ == "__main__":
    demonstrate_jwt_authentication()
    demonstrate_password_hashing()