---
title: "ĐÃ CÓ REPLICATION, TẠI SAO VẪN CẦN BACKUP TRÊN AWS?"
linkTitle: "Bài 2 – Replication và backup"
weight: 2
chapter: false
pre: "<b>3.2.</b> "
---

{{< blog_image file="replication_va_backup.png" alt="Sơ đồ sao lưu và khôi phục tài nguyên AWS giữa hai Region" width="2048" height="1006" >}}

*Phân biệt Replication, Backup và các cơ chế bảo vệ dữ liệu trong kiến trúc Cloud Computing.*

Trong kiến trúc Cloud Computing, bảo vệ dữ liệu là một trong những yếu tố quan trọng nhằm đảm bảo tính liên tục và khả năng phục hồi của hệ thống khi xảy ra sự cố.

Amazon Web Services (AWS) cung cấp nhiều giải pháp hỗ trợ bảo vệ dữ liệu, trong đó Replication và Backup là hai cơ chế thường được sử dụng.

Replication cho phép duy trì các bản sao dữ liệu ở nhiều vị trí khác nhau, trong khi Backup lại hỗ trợ lưu trữ dữ liệu phục vụ cho quá trình khôi phục.

Nhưng có một vấn đề đáng chú ý là dù dữ liệu đã được sao chép sang nhiều nơi, hệ thống vẫn có thể đối mặt với nguy cơ mất dữ liệu hoặc không thể khôi phục về trạng thái mong muốn.

Vậy câu hỏi đặt ra là:

Nếu dữ liệu được sao chép liên tục thông qua Replication, tại sao hệ thống vẫn cần Backup?

Để trả lời câu hỏi này, cần phân biệt rõ mục đích, cơ chế hoạt động và những giới hạn của từng giải pháp.

## Replication và Backup khác nhau như thế nào?

Replication là quá trình sao chép dữ liệu từ một hệ thống nguồn sang một hoặc nhiều hệ thống đích.

Cơ chế này thường được sử dụng để duy trì các bản sao dữ liệu tại nhiều vị trí khác nhau, góp phần giảm thiểu thời gian gián đoạn dịch vụ, hỗ trợ khả năng phục hồi khi xảy ra sự cố và đáp ứng nhu cầu phân phối dữ liệu giữa nhiều khu vực.

Một ví dụ phổ biến trên AWS là Amazon S3 Cross-Region Replication (CRR).

CRR cho phép tự động sao chép các đối tượng từ S3 Bucket ở một AWS Region sang Bucket thuộc Region khác theo các quy tắc được thiết lập.

Khi một đối tượng mới được tạo hoặc xuất hiện phiên bản mới, hệ thống có thể tự động sao chép phiên bản đó sang Bucket đích.

Nhờ vậy, dữ liệu được duy trì ở nhiều vị trí địa lý, giúp giảm sự phụ thuộc vào một khu vực lưu trữ duy nhất.

Tuy nhiên, Replication không được thiết kế để giải quyết mọi tình huống mất dữ liệu.

Giả sử một ứng dụng lưu trữ tài liệu trên Amazon S3. Trong quá trình cập nhật, một tệp quan trọng vô tình bị ghi đè bằng nội dung không chính xác.

Nếu phiên bản mới được sao chép sang Bucket đích, bản sao đó cũng có thể chứa nội dung sai.

Như vậy, mặc dù dữ liệu vẫn tồn tại ở hai vị trí khác nhau, việc khôi phục nội dung chính xác trước khi xảy ra lỗi vẫn có thể gặp khó khăn nếu không có cơ chế lưu giữ lịch sử phiên bản phù hợp.

Trong khi đó, Backup tập trung vào việc lưu giữ dữ liệu và các điểm khôi phục (Recovery Points), cho phép hệ thống phục hồi về một trạng thái trước đó.

Replication chủ yếu giải quyết nhu cầu duy trì bản sao dữ liệu, còn Backup tập trung vào khả năng khôi phục dữ liệu khi xảy ra sự cố.

Đây là điểm khác biệt quan trọng giữa hai cơ chế.

## Tại sao replication chưa đủ để bảo vệ dữ liệu?

Một trong những hiểu lầm thường gặp đó là cho rằng chỉ cần dữ liệu tồn tại ở nhiều vị trí thì nguy cơ mất dữ liệu đã được loại bỏ.

Trên thực tế, khả năng bảo vệ dữ liệu không chỉ phụ thuộc vào số lượng bản sao mà còn liên quan đến trạng thái, tính toàn vẹn và khả năng khôi phục của những bản sao đó.

Ví dụ, một doanh nghiệp sử dụng Amazon S3 để lưu trữ hình ảnh sản phẩm, hóa đơn điện tử và tài liệu khách hàng.

Để tăng khả năng phục hồi, doanh nghiệp cấu hình Cross-Region Replication nhằm duy trì bản sao tại một AWS Region khác.

Kiến trúc này có thể hỗ trợ việc duy trì dữ liệu ở nhiều khu vực và chuẩn bị cho các tình huống sự cố ảnh hưởng đến nơi lưu trữ chính.

Tuy nhiên, nếu ứng dụng gặp lỗi và liên tục ghi dữ liệu không chính xác, những phiên bản mới này vẫn có thể được sao chép sang hệ thống đích.

Khi đó, Replication tiếp tục thực hiện đúng chức năng được cấu hình, nhưng không tự động xác định được đâu là phiên bản dữ liệu hợp lệ.

Một tình huống khác là dữ liệu bị xóa do thao tác nhầm hoặc do tài khoản bị xâm nhập.

Với Amazon S3, hành vi sao chép thao tác xóa phụ thuộc vào các Replication Rules. Delete Marker có thể được sao chép nếu tính năng tương ứng được bật trong các trường hợp được hỗ trợ, nhưng mặc định không phải mọi thao tác xóa đều được nhân bản.

Do đó, không thể mặc định rằng xóa dữ liệu nguồn sẽ luôn xóa dữ liệu đích, hoặc dữ liệu ở Bucket đích chắc chắn được bảo vệ trước mọi thao tác không mong muốn.

Replication không thể thay thế hoàn toàn cho một chiến lược bảo vệ và khôi phục dữ liệu được thiết kế đầy đủ.

## Amazon S3 Versioning có thể hỗ trợ như thế nào?

Bên cạnh Replication, Amazon S3 cung cấp tính năng Versioning nhằm lưu giữ nhiều phiên bản của cùng một đối tượng.

Khi Versioning được bật, việc ghi đè một Object sẽ tạo ra phiên bản mới thay vì tự động thay thế hoàn toàn phiên bản cũ.

Nhờ vậy mà khi dữ liệu bị cập nhật sai, hệ thống có thể truy xuất phiên bản trước đó nếu phiên bản này vẫn được lưu giữ.

Ví dụ, một tệp báo cáo có tên `report.pdf` được cập nhật nhiều lần.

Với Versioning, mỗi lần cập nhật có thể tạo ra một Version ID khác nhau. Khi phát hiện phiên bản mới chứa nội dung không chính xác, phiên bản trước đó có thể được sử dụng để phục hồi.

Đây là một cơ chế hữu ích nhằm hạn chế rủi ro mất dữ liệu do ghi đè hoặc xóa nhầm.

Tuy nhiên, Versioning cũng tồn tại giới hạn.

Nếu các phiên bản cũ bị xóa vĩnh viễn hoặc chính sách quản lý vòng đời dữ liệu không phù hợp, khả năng khôi phục vẫn có thể bị ảnh hưởng.

Ngoài ra, Versioning không tự động đảm bảo rằng các phiên bản được bảo vệ trước mọi hành vi xóa hoặc thay đổi ngoài ý muốn.

Với những dữ liệu có yêu cầu lưu giữ nghiêm ngặt, Amazon S3 Object Lock có thể được sử dụng để bảo vệ các phiên bản đối tượng theo cơ chế Write Once, Read Many (WORM).

Điều này giúp ngăn chặn việc ghi đè hoặc xóa các phiên bản đang được bảo vệ trong thời gian lưu giữ, tùy theo chế độ và chính sách được cấu hình.

## AWS Backup và vai trò trong chiến lược khôi phục dữ liệu

AWS Backup là dịch vụ giúp quản lý và tự động hóa quá trình sao lưu cho nhiều loại tài nguyên AWS.

Thay vì phải xây dựng toàn bộ quy trình sao lưu riêng cho từng dịch vụ, AWS Backup hỗ trợ quản lý tập trung các chính sách và hoạt động sao lưu.

Một số thành phần quan trọng của AWS Backup bao gồm:

- Backup Plan: Xác định lịch sao lưu, thời gian lưu giữ và các quy tắc liên quan.
- Backup Vault: Nơi tổ chức và quản lý các Recovery Points.
- Recovery Point: Bản sao lưu được tạo tại một thời điểm hoặc theo cơ chế được hỗ trợ, dùng cho quá trình phục hồi.
- Backup Vault Lock: Hỗ trợ bảo vệ bản sao lưu trước các thao tác xóa hoặc thay đổi trái với chính sách lưu giữ.

Đối với Amazon S3, AWS Backup hỗ trợ cả sao lưu định kỳ và sao lưu liên tục.

Với Continuous Backup, AWS Backup có thể hỗ trợ Point-in-Time Recovery (PITR), cho phép khôi phục về một thời điểm được lựa chọn trong khoảng thời gian lưu giữ được hỗ trợ, tối đa 35 ngày.

Cơ chế này đặc biệt hữu ích khi cần phục hồi dữ liệu về trạng thái trước khi xảy ra lỗi ứng dụng hoặc thao tác sai.

Ngoài ra, việc tổ chức bản sao lưu trong các Backup Vault và áp dụng chính sách bảo vệ phù hợp còn giúp tăng khả năng kiểm soát hoạt động khôi phục.

Như vậy, AWS Backup không chỉ hỗ trợ tạo bản sao dữ liệu mà còn giúp quản lý vòng đời sao lưu, chính sách lưu giữ và các điểm khôi phục của hệ thống.

## Replication và Backup nên được kết hợp như thế nào?

Replication và Backup không phải hai cơ chế loại trừ lẫn nhau.

Trong nhiều kiến trúc AWS, chúng có thể được kết hợp để giải quyết những nhóm rủi ro khác nhau.

Replication hỗ trợ duy trì bản sao dữ liệu tại nhiều vị trí, trong khi Backup cung cấp các điểm khôi phục nhằm xử lý những tình huống như dữ liệu bị hỏng, ghi đè hoặc thay đổi ngoài mong muốn.

Một chiến lược bảo vệ dữ liệu có thể kết hợp Amazon S3 Versioning, S3 Replication và AWS Backup tùy theo mức độ quan trọng của dữ liệu.

Chẳng hạn, với hệ thống yêu cầu bảo vệ dữ liệu ở nhiều Region, Cross-Region Replication có thể hỗ trợ duy trì bản sao dữ liệu ở vị trí địa lý khác.

Đồng thời, AWS Backup có thể được sử dụng để duy trì lịch sử khôi phục theo chính sách xác định.

Đối với dữ liệu có tính chất đặc biệt quan trọng, việc lưu trữ bản sao lưu ở tài khoản AWS khác và sử dụng những cơ chế bảo vệ bất biến có thể giúp giảm nguy cơ bị tác động đồng thời từ cùng một tài khoản hoặc nhóm quyền quản trị.

Tuy nhiên, việc kết hợp nhiều cơ chế bảo vệ cũng làm tăng chi phí lưu trữ, truyền dữ liệu và vận hành.

Do đó, lựa chọn giải pháp cần dựa trên yêu cầu thực tế thay vì triển khai tất cả những dịch vụ sẵn có.

## RTO và RPO ảnh hưởng thế nào đến chiến lược Backup?

Trong quá trình thiết kế hệ thống, hai chỉ số quan trọng thường được sử dụng là Recovery Time Objective (RTO) và Recovery Point Objective (RPO).

RTO là mục tiêu về khoảng thời gian tối đa cho phép để khôi phục hệ thống hoặc dịch vụ sau khi xảy ra sự cố.

RPO là mục tiêu về mức độ mất dữ liệu có thể chấp nhận, thường được biểu thị bằng khoảng thời gian.

Ví dụ, nếu một hệ thống đặt mục tiêu RPO là 15 phút, chiến lược bảo vệ dữ liệu cần được thiết kế để mức mất dữ liệu không vượt quá khoảng thời gian mục tiêu đối với những tình huống sự cố đã xác định.

Nếu RTO được đặt ở mức một giờ, quy trình khôi phục phải được thiết kế và kiểm thử để đáp ứng khoảng thời gian đó.

Một hệ thống chỉ sử dụng Backup định kỳ có thể có thời gian khôi phục lâu hơn do cần thực hiện các bước tạo lại tài nguyên và phục hồi dữ liệu.

Trong khi đó, những kiến trúc sử dụng cơ chế dự phòng và Replication có thể hỗ trợ giảm thời gian phục hồi trong một số trường hợp.

Tuy nhiên, không có giải pháp nào tự động đáp ứng RTO và RPO nếu thiếu thiết kế phù hợp và kiểm thử thực tế.

Vì vậy, việc lựa chọn Backup hoặc Replication không chỉ là quyết định về công nghệ mà còn liên quan trực tiếp đến yêu cầu kinh doanh, mức độ quan trọng của hệ thống và chi phí đầu tư.

## Có Backup chưa chắc đã khôi phục dữ liệu

Một yếu tố quan trọng khác trong chiến lược bảo vệ dữ liệu là kiểm thử khả năng khôi phục.

Việc hệ thống đã tạo Backup thành công không đồng nghĩa với việc quá trình phục hồi chắc chắn sẽ thành công khi xảy ra sự cố.

Một bản sao lưu có thể gặp vấn đề do thiếu quyền truy cập, cấu hình mã hóa không phù hợp, thiếu tài nguyên phụ thuộc hoặc lỗi trong quy trình phục hồi.

Do đó, cần thực hiện các bài kiểm thử khôi phục định kỳ để xác minh tính toàn vẹn của dữ liệu và khả năng đáp ứng các mục tiêu RTO, RPO.

AWS Well-Architected Framework, đặc biệt là Reliability Pillar, cũng nhấn mạnh việc kiểm thử quy trình phục hồi như một phần quan trọng trong thiết kế hệ thống đáng tin cậy.

Giá trị thực sự của Backup không nằm ở số lượng bản sao lưu được tạo ra, mà nằm ở khả năng khôi phục dữ liệu một cách đáng tin cậy khi cần thiết.

## Kết luận

Replication, Versioning và Backup đều đóng vai trò quan trọng trong việc bảo vệ dữ liệu trên AWS, nhưng mỗi cơ chế hướng đến những mục tiêu khác nhau.

Replication hỗ trợ duy trì bản sao dữ liệu ở nhiều vị trí.

Versioning giúp lưu giữ lịch sử các phiên bản đối tượng.

Backup hỗ trợ xây dựng và quản lý các điểm khôi phục theo chính sách xác định.

Những cơ chế này có thể bổ sung cho nhau nhằm giảm thiểu rủi ro mất dữ liệu và nâng cao khả năng phục hồi của hệ thống.

Tuy nhiên, không có cơ chế riêng lẻ nào đảm bảo loại bỏ hoàn toàn mọi rủi ro.

Một chiến lược bảo vệ dữ liệu hiệu quả cần xem xét cả yêu cầu kinh doanh, đặc điểm dữ liệu, chi phí, quyền truy cập và khả năng phục hồi khi xảy ra sự cố.

Có nhiều bản sao dữ liệu không đồng nghĩa với việc hệ thống đã có khả năng khôi phục đáng tin cậy. Và có Backup cũng chưa đủ nếu khả năng phục hồi chưa từng được kiểm chứng.

Vậy nếu một hệ thống đã sử dụng Cross-Region Replication để sao chép dữ liệu giữa hai AWS Region, liệu có còn cần triển khai Backup hay không?

## tài liệu tham khảo

1. AWS – Disaster Recovery of Workloads on AWS — [https://docs.aws.amazon.com/.../disaster-recovery-options...](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html)
1. Amazon S3 – Replicating objects within and across Regions — [https://docs.aws.amazon.com/.../userguide/replication.html](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html)
1. Amazon S3 – Versioning — [https://docs.aws.amazon.com/.../userguide/Versioning.html](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html)
1. AWS Backup – Amazon S3 backups — [https://docs.aws.amazon.com/.../devguide/s3-backups.html](https://docs.aws.amazon.com/aws-backup/latest/devguide/s3-backups.html)
1. AWS Backup – Vault Lock — [https://docs.aws.amazon.com/.../devguide/vault-lock.html](https://docs.aws.amazon.com/aws-backup/latest/devguide/vault-lock.html)
1. AWS Well-Architected Framework – Reliability Pillar — [https://docs.aws.amazon.com/.../reliability.../welcome.html](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html)

[**#AWS**](https://www.facebook.com/hashtag/aws) [**#AmazonWebServices**](https://www.facebook.com/hashtag/amazonwebservices) [**#CloudComputing**](https://www.facebook.com/hashtag/cloudcomputing) [**#AWSBackup**](https://www.facebook.com/hashtag/awsbackup) [**#AmazonS3**](https://www.facebook.com/hashtag/amazons3) [**#DataProtection**](https://www.facebook.com/hashtag/dataprotection) [**#DisasterRecovery**](https://www.facebook.com/hashtag/disasterrecovery) [**#AWSLearning**](https://www.facebook.com/hashtag/awslearning) [**#CloudArchitecture**](https://www.facebook.com/hashtag/cloudarchitecture)
