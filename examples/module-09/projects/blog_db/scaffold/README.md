# 博客数据库设计 - 练习项目

## 项目描述

设计并实现一个博客系统的数据库，包括用户、文章、评论等表，使用SQLAlchemy ORM。

## 学习目标

- 掌握SQLAlchemy模型定义
- 理解数据库表之间的关系（一对一、一对多、多对多）
- 学会使用外键建立表关联
- 掌握复杂查询的编写
- 理解数据库设计的最佳实践

## 数据库设计要求

### 1. 表结构设计

#### 用户表 (users)
- `id`: 主键，自增整数
- `username`: 用户名，字符串，唯一，非空
- `email`: 邮箱，字符串，唯一，非空
- `password_hash`: 密码哈希，字符串
- `is_active`: 是否激活，布尔值，默认True
- `created_at`: 创建时间，时间戳

#### 分类表 (categories)
- `id`: 主键，自增整数
- `name`: 分类名称，字符串，唯一，非空
- `description`: 分类描述，文本
- `created_at`: 创建时间，时间戳

#### 标签表 (tags)
- `id`: 主键，自增整数
- `name`: 标签名称，字符串，唯一，非空
- `created_at`: 创建时间，时间戳

#### 文章表 (posts)
- `id`: 主键，自增整数
- `title`: 文章标题，字符串，非空
- `content`: 文章内容，长文本，非空
- `summary`: 文章摘要，文本
- `author_id`: 作者ID，外键关联users.id
- `category_id`: 分类ID，外键关联categories.id
- `is_published`: 是否发布，布尔值，默认False
- `view_count`: 浏览量，整数，默认0
- `created_at`: 创建时间，时间戳
- `updated_at`: 更新时间，时间戳

#### 评论表 (comments)
- `id`: 主键，自增整数
- `content`: 评论内容，文本，非空
- `author_id`: 评论者ID，外键关联users.id
- `post_id`: 文章ID，外键关联posts.id
- `parent_id`: 父评论ID，外键关联comments.id（用于回复功能）
- `is_approved`: 是否审核通过，布尔值，默认True
- `created_at`: 创建时间，时间戳

#### 文章标签关联表 (post_tags)
- `post_id`: 文章ID，外键关联posts.id
- `tag_id`: 标签ID，外键关联tags.id
- 联合主键：(post_id, tag_id)

### 2. 关系设计

- **用户 ↔ 文章**: 一对多（一个用户可以写多篇文章）
- **用户 ↔ 评论**: 一对多（一个用户可以写多条评论）
- **分类 ↔ 文章**: 一对多（一个分类可以有多篇文章）
- **文章 ↔ 评论**: 一对多（一篇文章可以有多条评论）
- **文章 ↔ 标签**: 多对多（一篇文章可以有多个标签，一个标签可以属于多篇文章）
- **评论 ↔ 评论**: 一对多（评论可以有回复，形成树状结构）

## 功能要求

### 1. 基本CRUD操作

#### 用户管理
- `create_user()`: 创建用户
- `get_user_by_id()`: 根据ID获取用户
- `get_user_by_username()`: 根据用户名获取用户

#### 分类管理
- `create_category()`: 创建分类
- `get_all_categories()`: 获取所有分类

#### 标签管理
- `create_tag()`: 创建标签
- `get_or_create_tag()`: 获取或创建标签

#### 文章管理
- `create_post()`: 创建文章（包括标签关联）
- `get_post_by_id()`: 根据ID获取文章
- `get_posts_by_author()`: 获取作者的所有文章
- `get_posts_by_category()`: 获取分类下的所有文章
- `get_published_posts()`: 获取已发布的文章
- `search_posts()`: 搜索文章
- `update_post_view_count()`: 更新文章浏览量

#### 评论管理
- `create_comment()`: 创建评论
- `get_post_comments()`: 获取文章的所有评论
- `get_comment_replies()`: 获取评论的回复

### 2. 统计功能

- `get_blog_statistics()`: 获取博客统计信息
- `get_popular_posts()`: 获取热门文章
- `get_recent_comments()`: 获取最新评论

## 实现步骤

### 第一步：定义模型
1. 完成所有模型类的字段定义
2. 设置正确的数据类型和约束
3. 定义表之间的关系

### 第二步：实现基本操作
1. 实现数据库连接和表创建
2. 实现基本的增删改查操作
3. 测试基本功能

### 第三步：实现复杂查询
1. 实现关联查询
2. 实现搜索功能
3. 实现统计功能

### 第四步：测试和优化
1. 编写测试用例
2. 测试所有功能
3. 优化查询性能

## 测试建议

1. 创建测试数据：
   - 创建3-5个用户
   - 创建2-3个分类
   - 创建5-10个标签
   - 创建10-20篇文章
   - 创建20-50条评论

2. 测试查询功能：
   - 测试按作者查询文章
   - 测试按分类查询文章
   - 测试文章搜索
   - 测试评论查询
   - 测试统计功能

3. 测试关系：
   - 验证文章与作者的关系
   - 验证文章与分类的关系
   - 验证文章与标签的多对多关系
   - 验证评论的层级关系

## 扩展挑战（可选）

1. 添加文章点赞功能（用户与文章的多对多关系）
2. 添加用户关注功能（用户与用户的多对多关系）
3. 添加文章收藏功能
4. 实现文章的软删除（添加deleted_at字段）
5. 添加文章版本管理
6. 实现全文搜索功能

## 参考资源

- [SQLAlchemy官方文档](https://docs.sqlalchemy.org/)
- [SQLAlchemy关系配置](https://docs.sqlalchemy.org/en/14/orm/relationships.html)
- [数据库设计最佳实践](https://www.sqlstyle.guide/)