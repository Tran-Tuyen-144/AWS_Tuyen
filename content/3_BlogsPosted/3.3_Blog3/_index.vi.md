---
title: "SECURITY GROUP VÀ NETWORK ACL: TẠI SAO AWS CẦN HAI LỚP KIỂM SOÁT LƯU LƯỢNG MẠNG?"
linkTitle: "Bài 3 – Security Group và Network ACL"
weight: 3
chapter: false
pre: "<b>3.3.</b> "
---

{{< blog_image file="security_group_va_network_acl.png" alt="Sơ đồ vị trí Security Group và Network ACL trong Amazon VPC" width="589" height="551" >}}

Trong Cloud Computing, việc bảo vệ hệ thống không chỉ dừng lại ở xác thực người dùng hay quản lý quyền truy cập tài nguyên. Một yếu tố quan trọng khác là kiểm soát lưu lượng mạng đi vào và đi ra khỏi các thành phần trong hệ thống.

Trên Amazon Web Services (AWS), khi triển khai máy chủ Amazon EC2 trong Amazon Virtual Private Cloud (VPC), hai cơ chế thường được sử dụng để kiểm soát lưu lượng là Security Group và Network Access Control List (Network ACL).

Cả hai đều có khả năng cho phép hoặc giới hạn lưu lượng mạng, nhưng chúng hoạt động ở những phạm vi khác nhau và có cách xử lý kết nối không giống nhau.

Điều này đặt ra một câu hỏi đáng chú ý:

Nếu Security Group đã có khả năng kiểm soát lưu lượng truy cập vào EC2 Instance, tại sao AWS vẫn cần Network ACL? Liệu sử dụng cả hai có thực sự cần thiết?

Để trả lời câu hỏi này, cần hiểu rõ cách mỗi cơ chế hoạt động và vai trò của chúng trong kiến trúc mạng AWS.

## security group – lớp bảo vệ trực tiếp cho tài nguyên

Security Group là cơ chế tường lửa ảo được AWS cung cấp để kiểm soát lưu lượng mạng của các tài nguyên được liên kết, chẳng hạn như Amazon EC2 Instance thông qua giao diện mạng.

Mỗi Security Group bao gồm các quy tắc Inbound và Outbound.

Inbound Rules quy định những lưu lượng nào được phép đi vào tài nguyên, trong khi Outbound Rules kiểm soát lưu lượng được phép gửi ra ngoài.

Ví dụ, một EC2 Instance được sử dụng để triển khai Web Server có thể được cấu hình cho phép kết nối HTTPS trên cổng TCP 443.

Nếu Security Group chỉ cho phép kết nối đến cổng 443, những yêu cầu đến các cổng khác sẽ không được chấp nhận, trừ khi có quy tắc phù hợp cho phép.

Một đặc điểm quan trọng của Security Group là chỉ hỗ trợ quy tắc Allow, không hỗ trợ quy tắc Deny tường minh.

Điều này có nghĩa là Security Group hoạt động dựa trên nguyên tắc chỉ cho phép những lưu lượng đã được khai báo. Những lưu lượng không phù hợp với bất kỳ quy tắc cho phép nào sẽ bị từ chối.

Khi một Security Group mới được tạo, mặc định nó không có Inbound Rule, nhưng có một Outbound Rule cho phép tất cả lưu lượng đi ra. Quy tắc Outbound mặc định này có thể được thay đổi để đáp ứng yêu cầu bảo mật.

Ngoài ra, Security Group hoạt động theo cơ chế Stateful.

Stateful có nghĩa là hệ thống theo dõi trạng thái các kết nối đã được cho phép.

Giả sử một người dùng gửi yêu cầu HTTPS đến Web Server và yêu cầu này được Security Group cho phép.

Khi Web Server phản hồi, lưu lượng trả về của kết nối đó được tự động cho phép mà không cần tạo thêm một Outbound Rule riêng chỉ dành cho phản hồi.

Cơ chế này giúp việc quản lý kết nối trở nên thuận tiện hơn, đặc biệt đối với các ứng dụng có nhiều yêu cầu và phản hồi liên tục.

## network acl – kiểm soát lưu lượng ở cấp độ subnet

Nếu Security Group bảo vệ các tài nguyên được liên kết thì Network ACL hoạt động ở phạm vi rộng hơn: Subnet.

Network ACL là danh sách các quy tắc kiểm soát lưu lượng mạng đi vào hoặc đi ra khỏi một Subnet trong Amazon VPC.

Mỗi Subnet phải được liên kết với một Network ACL, và một Network ACL có thể được liên kết với nhiều Subnet.

Khác với Security Group, Network ACL hỗ trợ cả hai loại quy tắc Allow và Deny.

Điều này cho phép quản trị viên chủ động chặn một số dải địa chỉ IP hoặc những loại lưu lượng nhất định.

Ví dụ, một hệ thống có thể cho phép truy cập HTTPS từ Internet nhưng muốn chặn một dải địa chỉ IP cụ thể do yêu cầu bảo mật.

Khi đó, Network ACL có thể được cấu hình với quy tắc Deny dành cho dải IP cần chặn.

Một đặc điểm khác là các quy tắc Network ACL được đánh số và xử lý theo thứ tự từ nhỏ đến lớn.

Khi lưu lượng khớp với một quy tắc, kết quả Allow hoặc Deny sẽ được áp dụng ngay mà không tiếp tục kiểm tra các quy tắc phía sau.

Vì vậy, thứ tự các quy tắc có ảnh hưởng trực tiếp đến kết quả kiểm soát truy cập.

Tuy nhiên, điểm khác biệt đáng chú ý nhất giữa Network ACL và Security Group nằm ở cơ chế Stateless.

Network ACL không tự động ghi nhớ trạng thái kết nối để cho phép lưu lượng phản hồi.

Điều này có nghĩa là nếu một yêu cầu đi vào Subnet được cho phép, lưu lượng phản hồi đi ra vẫn phải đáp ứng các Outbound Rules tương ứng.

Đối với những kết nối TCP, việc cấu hình Network ACL cần chú ý đến các cổng tạm thời (Ephemeral Ports) được sử dụng trong quá trình trao đổi dữ liệu.

Nếu chỉ cho phép lưu lượng đi vào cổng 443 nhưng không cấu hình phù hợp cho lưu lượng phản hồi, kết nối có thể gặp lỗi dù Security Group đã được thiết lập chính xác.

Đây là một trong những nguyên nhân khiến việc cấu hình Network ACL cần được thực hiện cẩn thận.

## khi một yêu cầu đi vào hệ thống, hai cơ chế phối hợp như thế nào?

Để hiểu rõ sự khác biệt, có thể xem xét một ứng dụng web được triển khai trên Amazon EC2.

Giả sử hệ thống có một EC2 Instance nằm trong Public Subnet, được cấu hình địa chỉ IP công khai và có đường định tuyến phù hợp đến Internet Gateway.

Người dùng bên ngoài Internet gửi yêu cầu HTTPS đến Web Server.

Khi yêu cầu được định tuyến đến Subnet, Network ACL liên kết với Subnet sẽ kiểm tra lưu lượng theo những quy tắc đã được cấu hình.

Nếu Network ACL cho phép, lưu lượng tiếp tục được Security Group của EC2 Instance kiểm tra.

Chỉ khi các cơ chế kiểm soát liên quan đều cho phép, yêu cầu mới có thể đến được ứng dụng.

Một tình huống đáng chú ý có thể xảy ra khi Security Group được cấu hình cho phép HTTPS từ mọi địa chỉ IPv4 thông qua `0.0.0.0/0`.

Tuy nhiên, Network ACL có một quy tắc Deny chặn lưu lượng từ dải địa chỉ `203.0.113.0/24`.

Khi một yêu cầu đến từ dải địa chỉ này, Network ACL có thể từ chối lưu lượng ngay tại ranh giới Subnet, dù Security Group đang cho phép HTTPS từ mọi địa chỉ.

Ví dụ trên cho thấy việc cho phép kết nối ở một lớp không có nghĩa kết nối chắc chắn sẽ được chấp nhận ở tất cả các lớp còn lại.

Đồng thời, các quy tắc Network ACL chỉ được đánh giá khi lưu lượng đi vào hoặc đi ra khỏi Subnet, không phải với mọi lưu lượng trao đổi giữa những tài nguyên nằm trong cùng Subnet.

Do đó, phạm vi kiểm soát của Security Group và Network ACL không hoàn toàn giống nhau.

## vì sao cần bảo mật nhiều lớp thay vì chỉ sử dụng một cơ chế?

Security Group có thể đáp ứng phần lớn yêu cầu kiểm soát truy cập trực tiếp đến tài nguyên.

Chẳng hạn, trong một ứng dụng gồm Web Server, Application Server và Database, các Security Group có thể được thiết kế để chỉ cho phép những thành phần cần thiết giao tiếp với nhau.

Web Server có thể nhận lưu lượng từ Application Load Balancer, trong khi Database chỉ chấp nhận kết nối từ tầng ứng dụng.

Đặc biệt, Security Group có thể tham chiếu một Security Group khác làm nguồn hoặc đích trong các trường hợp được AWS hỗ trợ, giúp việc kiểm soát giao tiếp giữa các tầng ứng dụng linh hoạt hơn.

Trong khi đó, Network ACL có thể được sử dụng để bổ sung các quy tắc kiểm soát ở cấp Subnet.

Ví dụ, một tổ chức có thể thiết lập Network ACL nhằm giới hạn một số dải IP không được truy cập vào những Subnet nhất định.

Cơ chế này giúp tạo thêm một lớp kiểm soát độc lập với các quy tắc của Security Group.

Nếu Security Group bị cấu hình quá rộng do nhầm lẫn, một Network ACL được thiết kế phù hợp vẫn có thể ngăn chặn những loại lưu lượng đã được quy định từ trước.

Đây là một ví dụ của nguyên tắc Defense in Depth, hay còn gọi là phòng thủ nhiều lớp.

Thay vì chỉ phụ thuộc vào một cơ chế duy nhất, hệ thống sử dụng nhiều lớp kiểm soát nhằm giảm nguy cơ một sai sót cấu hình dẫn đến việc mở rộng quyền truy cập ngoài mong muốn.

Tuy nhiên, bảo mật nhiều lớp không đồng nghĩa với việc cần tạo càng nhiều quy tắc càng tốt.

Các quy tắc quá phức tạp hoặc chồng chéo có thể khiến việc vận hành và xử lý sự cố trở nên khó khăn hơn.

Vì vậy, Security Group thường là cơ chế kiểm soát mạng chính cho tài nguyên, còn Network ACL có thể đóng vai trò bổ sung trong những trường hợp cần kiểm soát ở cấp Subnet.

## những sai lầm thường gặp khi cấu hình security group và network acl

Một trong những sai lầm phổ biến là cho rằng khi Security Group đã cho phép kết nối thì mọi lưu lượng liên quan chắc chắn sẽ được truyền thành công.

Trên thực tế, kết nối còn phụ thuộc vào Network ACL, Route Table, địa chỉ IP và những thành phần mạng khác.

Một sai lầm khác là áp dụng cách cấu hình Stateful của Security Group cho Network ACL.

Nếu Network ACL không có các quy tắc phù hợp cho lưu lượng phản hồi, yêu cầu có thể được gửi đến máy chủ nhưng kết nối vẫn không thể hoàn thành.

Ngoài ra, cần phân biệt giữa Default Network ACL và Custom Network ACL.

Default Network ACL của VPC thường cho phép toàn bộ lưu lượng Inbound và Outbound ở cấu hình ban đầu.

Ngược lại, một Custom Network ACL mới được tạo sẽ từ chối lưu lượng cho đến khi có các quy tắc Allow phù hợp.

Vì vậy, việc thay thế Network ACL mặc định bằng một Custom Network ACL mà chưa thiết lập đầy đủ quy tắc có thể làm gián đoạn kết nối mạng.

Bên cạnh đó, Network ACL không thể thay thế hoàn toàn các cơ chế bảo mật khác như xác thực người dùng, quản lý quyền IAM, bảo mật ứng dụng hoặc kiểm soát lưu lượng ở tầng ứng dụng.

Security Group và Network ACL chủ yếu giải quyết vấn đề kiểm soát lưu lượng mạng trong phạm vi chức năng của chúng.

Đối với những hệ thống phức tạp hơn, AWS còn cung cấp các dịch vụ như AWS Network Firewall để hỗ trợ những yêu cầu kiểm tra và lọc lưu lượng chuyên sâu.

## kết luận

Security Group và Network ACL đều đóng vai trò quan trọng trong việc kiểm soát lưu lượng mạng trên Amazon VPC, nhưng mỗi cơ chế được thiết kế cho một phạm vi và mục đích khác nhau.

Security Group kiểm soát kết nối của các tài nguyên được liên kết, sử dụng các quy tắc Allow và hoạt động theo cơ chế Stateful.

Network ACL kiểm soát lưu lượng ở cấp Subnet, hỗ trợ cả Allow và Deny, đồng thời hoạt động theo cơ chế Stateless.

Sự khác biệt này cho phép các hệ thống AWS áp dụng những chính sách bảo mật phù hợp tại nhiều cấp độ.

Điều quan trọng không phải là lựa chọn Security Group hoặc Network ACL, mà là hiểu rõ vai trò của từng cơ chế và sử dụng chúng khi thực sự cần thiết.

Một hệ thống được bảo vệ tốt không chỉ phụ thuộc vào việc chặn những kết nối không mong muốn, mà còn phụ thuộc vào khả năng xác định chính xác những kết nối nào cần được cho phép.

Vậy khi xây dựng một ứng dụng trên Amazon VPC, liệu chỉ sử dụng Security Group đã đủ an toàn, hay cần bổ sung Network ACL để tăng cường khả năng bảo vệ?

Câu trả lời phụ thuộc vào yêu cầu bảo mật, mức độ phức tạp và kiến trúc của từng hệ thống.

## tài liệu tham khảo

1. AWS Documentation – Infrastructure security in Amazon VPC — [https://docs.aws.amazon.com/.../infrastructure-security.html](https://docs.aws.amazon.com/vpc/latest/userguide/infrastructure-security.html)
1. AWS Documentation – Security group rules — [https://docs.aws.amazon.com/.../security-group-rules.html](https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html)
1. AWS Documentation – Control subnet traffic with network access control lists — [https://docs.aws.amazon.com/.../use.../vpc-network-acls.html](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html)
1. AWS Documentation – Network ACL rules — [https://docs.aws.amazon.com/.../userguide/nacl-rules.html](https://docs.aws.amazon.com/vpc/latest/userguide/nacl-rules.html)
1. AWS Documentation – Security best practices for Amazon VPC — [https://docs.aws.amazon.com/.../vpc-security-best...](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-best-practices.html)

[**#AWS**](https://www.facebook.com/hashtag/aws) [**#AmazonWebServices**](https://www.facebook.com/hashtag/amazonwebservices) [**#CloudComputing**](https://www.facebook.com/hashtag/cloudcomputing) [**#AmazonVPC**](https://www.facebook.com/hashtag/amazonvpc) [**#SecurityGroup**](https://www.facebook.com/hashtag/securitygroup) [**#NetworkACL**](https://www.facebook.com/hashtag/networkacl) [**#CloudSecurity**](https://www.facebook.com/hashtag/cloudsecurity) [**#AWSLearning**](https://www.facebook.com/hashtag/awslearning) [**#CloudArchitecture**](https://www.facebook.com/hashtag/cloudarchitecture)
